from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Free hai kya? 💖</title>
    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #ffd6e7, #ffeebf);
            overflow: hidden;
        }

        .card {
            width: min(92vw, 520px);
            background: rgba(255, 255, 255, 0.92);
            backdrop-filter: blur(8px);
            border-radius: 28px;
            padding: 36px 28px;
            text-align: center;
            box-shadow: 0 16px 40px rgba(0, 0, 0, 0.15);
            position: relative;
        }

        h1 {
            margin: 0 0 14px;
            font-size: 2.1rem;
            color: #ff3b7a;
        }

        p {
            margin: 0 0 28px;
            font-size: 1.05rem;
            color: #555;
        }

        .buttons {
            position: relative;
            height: 180px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 18px;
        }

        button {
            border: none;
            border-radius: 999px;
            padding: 14px 28px;
            font-size: 1.05rem;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.25s ease;
            box-shadow: 0 8px 18px rgba(0, 0, 0, 0.12);
        }

        #yesBtn {
            background: #ff4d88;
            color: white;
            transform: scale(1);
        }

        #yesBtn:hover {
            transform: scale(1.05);
        }

        #noBtn {
            background: #f2f2f2;
            color: #444;
            position: relative;
        }

        .message {
            margin-top: 18px;
            min-height: 28px;
            font-size: 1rem;
            color: #7a2b53;
            font-weight: 600;
        }

        .hearts {
            position: fixed;
            inset: 0;
            pointer-events: none;
            overflow: hidden;
        }

        .heart {
            position: absolute;
            font-size: 20px;
            animation: floatUp 3s linear forwards;
        }

        @keyframes floatUp {
            0% {
                transform: translateY(0) scale(0.7);
                opacity: 1;
            }
            100% {
                transform: translateY(-180px) scale(1.4);
                opacity: 0;
            }
        }
    </style>
</head>
<body>
    <div class="hearts" id="hearts"></div>

    <div class="card">
        <h1>Free hai kya? 💘</h1>
        <p>Bas honestly bata do... but thoda dhyaan se 😌</p>

        <div class="buttons" id="buttonArea">
            <button id="yesBtn">Yes 💖</button>
            <button id="noBtn">No 🙈</button>
        </div>

        <div class="message" id="message"></div>
    </div>

    <script>
        const yesBtn = document.getElementById('yesBtn');
        const noBtn = document.getElementById('noBtn');
        const msg = document.getElementById('message');
        const buttonArea = document.getElementById('buttonArea');
        const hearts = document.getElementById('hearts');

        let noClicks = 0;
        let yesScale = 1;
        let floating = false;
        let moveInterval = null;

        const teasingLines = [
            "Soch lo... Yes better lag raha hai 😌",
            "No ka option thoda weak hai actually 😏",
            "Arre arre, Yes pe click kar do na 💕",
            "Itna bhi kya sharmaana 😆",
            "Last warning: Yes is destiny 💘"
        ];

        function createHeartBurst() {
            for (let i = 0; i < 10; i++) {
                const heart = document.createElement('div');
                heart.className = 'heart';
                heart.textContent = ['💖', '💘', '💕', '💗'][Math.floor(Math.random() * 4)];
                heart.style.left = Math.random() * 100 + 'vw';
                heart.style.bottom = Math.random() * 20 + 'px';
                heart.style.animationDuration = (2 + Math.random() * 1.5) + 's';
                hearts.appendChild(heart);

                setTimeout(() => heart.remove(), 3200);
            }
        }

        function moveNoButton() {
            const areaRect = buttonArea.getBoundingClientRect();
            const btnRect = noBtn.getBoundingClientRect();

            const maxX = areaRect.width - btnRect.width;
            const maxY = areaRect.height - btnRect.height;

            const randomX = Math.max(0, Math.random() * maxX);
            const randomY = Math.max(0, Math.random() * maxY);

            noBtn.style.position = 'absolute';
            noBtn.style.left = randomX + 'px';
            noBtn.style.top = randomY + 'px';
        }

        noBtn.addEventListener('click', () => {
            if (!floating && noClicks < 5) {
                yesScale += 0.35;
                yesBtn.style.transform = `scale(${yesScale})`;
                msg.textContent = teasingLines[noClicks] || "Nice try 😜";
                noClicks++;

                if (noClicks === 5) {
                    floating = true;
                    msg.textContent = "Ab No bhaagega 😆 Catch it if you can!";
                    moveNoButton();
                    moveInterval = setInterval(moveNoButton, 700);
                }
            }
        });

        noBtn.addEventListener('mouseenter', () => {
            if (floating) {
                moveNoButton();
            }
        });

        yesBtn.addEventListener('click', () => {
            msg.textContent = "Hehe, I knew it 😍✨";
            createHeartBurst();
            yesBtn.textContent = "Yayyy 💖";
        });
    </script>
</body>
</html>
"""


@app.route('/')
def home():
    return render_template_string(HTML)


if __name__ == '__main__':
    app.run(debug=True)
