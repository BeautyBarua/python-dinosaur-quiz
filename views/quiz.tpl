
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Dinosaur Quiz</title>
</head>
<body>
    <h1>Dinosaur Trivia Quiz</h1>
    <p>Facts sourced from the Natural History Museum Dino Directory.</p>

    % if results:
        <h2>Your Score: {{score}} / {{total}}</h2>

        % for item in results:
            <div>
                <p><strong>Question {{item["number"]}}:</strong> {{item["question"]}}</p>
                <p>Your answer: {{item["user_answer"]}}</p>
                <p>Correct answer: {{item["correct_answer"]}}</p>

                % if item["is_correct"]:
                    <p>Result: Correct!</p>
                % else:
                    <p>Result: Incorrect</p>
                % end
            </div>
            <hr>
        % end

        <p><a href="/quiz">Play Again</a></p>

    % else:
        <form action="/quiz" method="post">
            % index = 0

            % for q in questions:
                <div>
                    <p><strong>Question {{index + 1}}:</strong> {{q["question"]}}</p>

                    % for option in q["options"]:
                        <label>
                            <input type="radio" name="q_{{index}}" value="{{option}}" required>
                            {{option}}
                        </label><br>
                    % end
                </div>
                <hr>
                % index += 1
            % end

            <button type="submit">Submit Quiz</button>
        </form>
    % end
</body>
</html>
