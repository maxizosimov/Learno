# Personal practice platform: design

## Intent
A practice platform for one person preparing for Python software engineering interviews at big tech and startups.
It should stop small syntax problems from blocking them, notice what they are weak at, and choose what to do next.

## Goals
- Thousands of questions in a local database, filterable by difficulty, topic, company and big tech / startup.
- Record failures, time, coach use and mistake types; pick the next question from them; move on once a skill is shown.
- A local coach for syntax, errors and Python basics that never gives the approach or the solution.
- A second mode for real-world work: fix bugs, extend code, build small programs, design systems. Timed, multi-file.

## Constraints
- Question text from LeetCode and the company lists stay on this computer (`data/`, gitignored). The public site has only original content.
- Company labels are reports from public lists, not facts, and the app says so.
- Python 3.10+ standard library only to run the app. The website version must keep working without the server.
- Downloaded reference solutions only run in a sandbox with no network and no file writes.
- A question is kept only if its reference solution passes its tests.

## Approaches considered
1. **Small local server with SQLite, same web app (chosen).** Real database, keeps the public site static.
2. Everything as static JSON files. No server, but progress lives in browser storage and thousands of files.
3. Rewrite on a web framework. More moving parts for one user, and throws away a working app.

## Decisions
- **Scoring is fixed rules**, so it is predictable and testable. The local model only puts the pattern into words.
- **Clean solve:** solved without the coach, at most 2 failed submits, inside the time target (Basic 20, Easy 15, Medium 30, Hard 50 minutes).
- **Basics first:** 146 original steps teach numbers to recursion, one idea at a time. The last three steps of a topic are its checkpoint. Beginner problems from MBPP are extra practice and never count as steps.
- **Readings:** one original page per topic. On interview questions it stays closed until asked for, because the technique is a hint.
- **Moving on:** 3 clean solves among the last 5 questions at a level clears it. Easy and Medium cleared means the topic is done; Hard is optional.
- **Retries:** a question that wasn't solved cleanly comes back after 3 days.
- **The coach never receives the question**, tests or reference solution, only the learner's code and the error.
  Replies are held back and checked; solution-like code or an approach the learner hasn't named is blocked.
- **Real-world exercises are original**, labelled by interview style and not by company.
- **Bug hunts** are also made from the local bank by breaking a working solution in one place and checking the tests catch it.
