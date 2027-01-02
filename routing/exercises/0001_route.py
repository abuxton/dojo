"""Route each request twice: to an agent, then to a model. Lesson 0001.

No model is called. The requests, their right answers and the costs are made up,
so that you can see the routing and nothing else.

    python3 0001_route.py                  # the practice requests
    python3 0001_route.py --threshold 0.3  # send more to the large model
    python3 0001_route.py --unseen         # requests you haven't tuned on
"""

import argparse
import json
import re
from pathlib import Path

# Router 1 reads these. They say what each agent is for.
AGENTS = {
    "hardware": "Pico and Flipper boards: pins, sensor wiring, serial output",
    "infrastructure": "Docker, Nomad and Ansible: containers, jobs, playbooks",
    "writer": "Lessons, notes and blog posts: spelling, structure, argument",
}
FALLBACK = "general"

# Router 2 picks one of these. The number is the made-up cost of one request.
MODELS = {"small": 1, "large": 10}

IGNORE = {"a", "and", "for", "of", "the", "to"}


def words(text):
    """Lower-case words, with a plural or possessive 's' taken off."""
    found = re.findall(r"[a-z]+", text.lower().replace("'s", ""))
    return {word.removesuffix("s") for word in found} - IGNORE


def pick_agent(text):
    """Who should do it? The agent whose description shares most words."""
    shared = {name: len(words(text) & words(about))
              for name, about in AGENTS.items()}
    best = max(shared, key=shared.get)
    return best if shared[best] > 0 else FALLBACK


def difficulty(text):
    """How hard is it, from 0 to 1? A first guess: longer means harder."""
    return min(len(text.split()) / 40, 1)


def pick_model(text, threshold):
    """How capable must the model be?"""
    return "large" if difficulty(text) >= threshold else "small"


def good_enough(model, needs):
    return model == "large" or needs == "small"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--threshold", type=float, default=0.5)
    parser.add_argument("--unseen", action="store_true")
    args = parser.parse_args()

    data = json.loads(Path(__file__).with_name("0001_requests.json").read_text())
    requests = data["unseen" if args.unseen else "practice"]

    right_agent = good = cost = sent_large = 0
    print(f"{'request':<36}{'agent':<16}{'hard?':<7}{'model':<7}problem")
    for request in requests:
        text, needs = request["text"], request["needs"]
        agent, model = pick_agent(text), pick_model(text, args.threshold)
        problems = []
        if agent != request["agent"]:
            problems.append(f"wrong agent, wanted {request['agent']}")
        if not good_enough(model, needs):
            problems.append("model too small")
        elif model != needs:
            problems.append("paid too much")
        print(f"{text[:33]:<36}{agent:<16}{difficulty(text):<7.2f}{model:<7}{'; '.join(problems)}")
        right_agent += agent == request["agent"]
        good += good_enough(model, needs)
        cost += MODELS[model]
        sent_large += model == "large"

    total = len(requests)
    easy = sum(request["needs"] == "small" for request in requests)
    # Send the same number to the large model, but pick which ones at random.
    # On average, this many answers are good enough:
    by_chance = easy + (total - easy) * sent_large / total

    print(f"\nRight agent: {right_agent} of {total}\n")
    print(f"{'model policy':<18}{'good enough':<14}cost")
    print(f"{'all small':<18}{easy:<14}{total * MODELS['small']}")
    print(f"{'all large':<18}{total:<14}{total * MODELS['large']}")
    print(f"{'your router':<18}{good:<14}{cost}")
    print(f"{'same mix, random':<18}{by_chance:<14.1f}{cost}")


if __name__ == "__main__":
    main()
