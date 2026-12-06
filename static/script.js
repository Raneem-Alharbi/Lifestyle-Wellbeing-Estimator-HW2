/* ==========================================================
   script.js  -  Lifestyle Wellbeing Estimator (DS432)
   Works with index.html as-is (same element ids).
   What it does:
     1) Validates all 6 inputs (required + allowed ranges)
     2) Shows clear error messages in #errorMessage
     3) Applies simple if / else rules -> Low / Medium / High
     4) Shows the SIMULATED result in #result
   NOTE: This is a simulation, not real ML and not a medical diagnosis.
   ========================================================== */

"use strict";

document.addEventListener("DOMContentLoaded", function () {
  var form = document.getElementById("wellbeingForm");
  var errorBox = document.getElementById("errorMessage");
  var resultBox = document.getElementById("result");

  // If the page does not contain the expected elements, stop quietly.
  if (!form || !errorBox || !resultBox) {
    return;
  }

  // Allowed ranges (must match the min / max in index.html)
  var RULES = {
    age:         { label: "Age",                min: 18, max: 64, integer: true },
    sleepHours:  { label: "Sleep hours",        min: 1,  max: 12, integer: false },
    workHours:   { label: "Work/study hours",   min: 20, max: 60, integer: true },
    screenTime:  { label: "Screen time",        min: 2,  max: 8,  integer: false }
  };

  form.addEventListener("submit", function (event) {
    event.preventDefault();   // stay on the page
    clearMessages();

    var data = readForm();
    var errors = validate(data);

    if (errors.length > 0) {
      showErrors(errors);
      return;
    }

    var outcome = estimateWellbeing(data);
    showResult(outcome);
  });

  /* ---------- 1) Read the form ---------- */
  function readForm() {
    var stressChecked = form.querySelector('input[name="stressLevel"]:checked');
    return {
      age:           document.getElementById("age").value.trim(),
      sleepHours:    document.getElementById("sleepHours").value.trim(),
      workHours:     document.getElementById("workHours").value.trim(),
      screenTime:    document.getElementById("screenTime").value.trim(),
      exerciseLevel: document.getElementById("exerciseLevel").value,
      stressLevel:   stressChecked ? stressChecked.value : ""
    };
  }

  /* ---------- 2) Validate ---------- */
  function validate(data) {
    var errors = [];

    Object.keys(RULES).forEach(function (id) {
      var rule = RULES[id];
      var raw = data[id];

      if (raw === "") {
        errors.push({ id: id, text: rule.label + " is required." });
        return;
      }

      var num = Number(raw);
      if (!isFinite(num)) {
        errors.push({ id: id, text: rule.label + " must be a valid number." });
        return;
      }
      if (rule.integer && Math.floor(num) !== num) {
        errors.push({ id: id, text: rule.label + " must be a whole number." });
        return;
      }
      if (num < rule.min || num > rule.max) {
        errors.push({
          id: id,
          text: rule.label + " must be between " + rule.min + " and " + rule.max + "."
        });
        return;
      }
      data[id] = num; // store as a real number for the rules below
    });

    if (data.exerciseLevel === "") {
      errors.push({ id: "exerciseLevel", text: "Please choose an exercise level." });
    }
    if (data.stressLevel === "") {
      errors.push({ id: "stressLow", text: "Please select a stress level." });
    }

    return errors;
  }

  /* ---------- 3) Simple if / else rules ---------- */
  function estimateWellbeing(data) {
    var score = 0;

    // Sleep
    if (data.sleepHours >= 7 && data.sleepHours <= 9) {
      score += 2;
    } else if ((data.sleepHours >= 6 && data.sleepHours < 7) || (data.sleepHours > 9 && data.sleepHours <= 10)) {
      score += 1;
    } else {
      score += 0;
    }

    // Stress
    if (data.stressLevel === "Low") {
      score += 2;
    } else if (data.stressLevel === "Moderate") {
      score += 1;
    } else {
      score += 0;
    }

    // Exercise
    if (data.exerciseLevel === "High") {
      score += 2;
    } else if (data.exerciseLevel === "Moderate") {
      score += 1;
    } else {
      score += 0;
    }

    // Screen time
    if (data.screenTime <= 3) {
      score += 2;
    } else if (data.screenTime <= 5) {
      score += 1;
    } else {
      score += 0;
    }

    // Final level (score is from 0 to 8)
    var level;
    if (score >= 6) {
      level = "High";
    } else if (score >= 3) {
      level = "Medium";
    } else {
      level = "Low";
    }

    return { level: level, score: score, maxScore: 8 };
  }

  /* ---------- 4) Show messages ---------- */
  function showErrors(errors) {
    var list = document.createElement("ul");
    errors.forEach(function (err) {
      var li = document.createElement("li");
      li.textContent = err.text;
      list.appendChild(li);

      var field = document.getElementById(err.id);
      if (field) {
        field.classList.add("input-error");
        field.setAttribute("aria-invalid", "true");
      }
    });

    errorBox.appendChild(list);
    errorBox.setAttribute("role", "alert");
    errorBox.classList.add("show");
    errorBox.style.display = "block";   // works even if style.css has no .show rule

    resultBox.className = "result-box";
    resultBox.innerHTML = "<p>Your simulated result will appear here.</p>";

    // Move focus to the first problem
    var first = document.getElementById(errors[0].id);
    if (first && typeof first.focus === "function") {
      first.focus();
    }
  }

  function showResult(outcome) {
    var messages = {
      Low:    "Your habits suggest room for improvement. Better sleep, less screen time and more exercise may help.",
      Medium: "Your habits are balanced in some areas and could improve in others.",
      High:   "Your habits look healthy overall. Keep it up!"
    };

    resultBox.className = "result-box result-" + outcome.level.toLowerCase();
    resultBox.innerHTML = "";

    var title = document.createElement("h3");
    title.textContent = "Simulated Result: " + outcome.level + " Well-being";

    var score = document.createElement("p");
    score.textContent = "Score: " + outcome.score + " / " + outcome.maxScore;

    var msg = document.createElement("p");
    msg.textContent = messages[outcome.level];

    var note = document.createElement("p");
    note.className = "result-note";
    note.textContent = "This is a simulated result for a class project. It is not real machine learning and not a medical diagnosis.";

    resultBox.appendChild(title);
    resultBox.appendChild(score);
    resultBox.appendChild(msg);
    resultBox.appendChild(note);
    resultBox.setAttribute("aria-live", "polite");
  }

  function clearMessages() {
    errorBox.innerHTML = "";
    errorBox.classList.remove("show");
    errorBox.style.display = "none";
    errorBox.removeAttribute("role");

    var marked = form.querySelectorAll(".input-error");
    for (var i = 0; i < marked.length; i++) {
      marked[i].classList.remove("input-error");
      marked[i].removeAttribute("aria-invalid");
    }
  }
});
