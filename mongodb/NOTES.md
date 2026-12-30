# Teaching Notes

- Mission: build confidence using MongoDB in local application projects.
- Prefer short, hands-on lessons connected to the existing local labs.
- Start with core application data concepts before cloud operations or advanced services.
- This course is on the Dojo board (`../index.html`). When you add a lesson, add it to `course.json`, the README table and `lessons/index.html`, then run `python3 common/teach/build_board.py` from the repo root.
- The course keeps its own `assets/course.css` and `assets/quiz.js` (its quiz uses a "Check answer" button), as only this course uses them. `course.css` only adds components: the look comes from the shared `common/teach/assets/style.css`.
- The Kubernetes quickstart (`kubernetes/`, `scripts/*kubernetes*`) has no lesson yet.
