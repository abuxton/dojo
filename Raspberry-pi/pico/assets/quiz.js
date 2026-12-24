// Quiz component. Mark up each question as:
//
// <fieldset data-answer="b" data-why="Why b is right.">
//   <legend>Question?</legend>
//   <label><input type="radio" name="q1" value="a"> ...</label>
//   <label><input type="radio" name="q1" value="b"> ...</label>
// </fieldset>
//
// inside <form class="quiz">. Feedback appears as soon as an answer is picked.
document.querySelectorAll("form.quiz fieldset").forEach(function (set) {
  var feedback = document.createElement("div");
  feedback.className = "feedback";
  feedback.setAttribute("aria-live", "polite");
  set.appendChild(feedback);

  set.addEventListener("change", function (event) {
    var right = event.target.value === set.dataset.answer;
    feedback.className = "feedback " + (right ? "right" : "wrong");
    feedback.textContent = right
      ? "Right. " + (set.dataset.why || "")
      : "Not quite. Think it through again, then try another answer.";
  });
});
