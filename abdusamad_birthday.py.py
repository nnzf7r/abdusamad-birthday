
import os
import json
import html
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

# ===== PERSONAL SETTINGS =====
DEFAULT_NAME = "Do'stim"
WISH = "Baxt, sog'lik va barcha orzularing ushalsin!"
TITLE = "Happy Birthday!"
# ==============================

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Happy Birthday!</title>

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    min-height: 100vh;
    background: linear-gradient(135deg, #170d2b, #382052, #160d29);
    color: white;
    font-family: Arial, sans-serif;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
}

.container {
    text-align: center;
    width: 100%;
    padding: 20px;
    position: relative;
    z-index: 2;
}

h1 {
    color: #ffd166;
    font-size: clamp(27px, 6vw, 46px);
    text-shadow: 0 0 20px #ff8fab;
    animation: glow 2s infinite alternate;
}

@keyframes glow {
    from { text-shadow: 0 0 10px #ff8fab; }
    to { text-shadow: 0 0 30px #ffd166; }
}

.message {
    color: #f4d9ff;
    font-size: 19px;
    margin: 15px;
}

.cake {
    position: relative;
    width: 280px;
    height: 270px;
    margin: 100px auto 20px;
}

.layer {
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    border-radius: 12px 12px 18px 18px;
    box-shadow: 0 8px 15px #0005;
}

.bottom {
    width: 280px;
    height: 90px;
    bottom: 0;
    background: #9b4b62;
}

.middle {
    width: 220px;
    height: 75px;
    bottom: 90px;
    background: #f28ca8;
}

.top {
    width: 155px;
    height: 65px;
    bottom: 165px;
    background: #ffd166;
}

.icing {
    position: absolute;
    width: 100%;
    height: 18px;
    top: 0;
    background: #fff0f3;
    border-radius: 50%;
}

.candle {
    position: absolute;
    bottom: 230px;
    width: 12px;
    height: 48px;
    background: repeating-linear-gradient(
        45deg, #4cc9f0, #4cc9f0 5px, white 5px, white 9px
    );
    border-radius: 3px;
    z-index: 5;
}

.c1 { left: 91px; }
.c2 { left: 134px; }
.c3 { left: 177px; }

.flame {
    position: absolute;
    top: -22px;
    left: 1px;
    width: 10px;
    height: 19px;
    background: #ffbd00;
    border-radius: 50% 50% 30% 30%;
    box-shadow: 0 0 15px #ff8c00;
    animation: flicker .4s infinite alternate;
}

@keyframes flicker {
    from { transform: scale(1) rotate(-5deg); }
    to { transform: scale(1.2) rotate(5deg); }
}

button {
    background: linear-gradient(45deg, #ff7eb3, #ffca7a);
    color: #351b40;
    border: none;
    padding: 14px 28px;
    border-radius: 30px;
    font-size: 16px;
    font-weight: bold;
    cursor: pointer;
    box-shadow: 0 5px 20px #ff7eb355;
    transition: .3s;
}

button:hover {
    transform: scale(1.08);
}

#hint {
    color: #d7c4ef;
    font-size: 14px;
    margin-top: 15px;
}

#confetti {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 1;
}

.heart {
    position: fixed;
    bottom: -30px;
    color: #ff91b5;
    animation: float 6s linear infinite;
    pointer-events: none;
}

@keyframes float {
    to {
        transform: translateY(-110vh) rotate(360deg);
        opacity: 0;
    }
}

</style>
</head>

<body>

<canvas id="confetti"></canvas>

<div class="container">

    <h1 id="heading"></h1>

    <p class="message" id="wish"></p>

    <div class="cake">

        <div class="candle c1"><div class="flame"></div></div>
        <div class="candle c2"><div class="flame"></div></div>
        <div class="candle c3"><div class="flame"></div></div>

        <div class="layer top"><div class="icing"></div></div>
        <div class="layer middle"><div class="icing"></div></div>
        <div class="layer bottom"><div class="icing"></div></div>

    </div>

    <button id="blow">🕯️ Blow the candles!</button>

    <p id="hint">Make a wish and click the button! 💗</p>

</div>

<script>

const NAME = __NAME_JSON__;
const WISH = __WISH_JSON__;

document.getElementById("heading").textContent =
    "Happy Birthday, " + NAME + "! 🎂";

document.getElementById("wish").textContent = WISH;

const flames = document.querySelectorAll(".flame");
const button = document.getElementById("blow");
const hint = document.getElementById("hint");

let lit = true;

button.addEventListener("click", () => {

    lit = !lit;

    flames.forEach(flame => {
        flame.style.display = lit ? "block" : "none";
    });

    if (!lit) {
        button.textContent = "✨ Light the candles again";
        hint.textContent = "Your wish is on its way! 💗";
        celebrate();
    } else {
        button.textContent = "🕯️ Blow the candles!";
        hint.textContent = "Make a wish and click the button! 💗";
    }

});

// CONFETTI ANIMATION

const canvas = document.getElementById("confetti");
const ctx = canvas.getContext("2d");

let W, H;

function resize() {
    W = canvas.width = window.innerWidth;
    H = canvas.height = window.innerHeight;
}

window.addEventListener("resize", resize);
resize();

const colors = [
    "#ff595e", "#ffca3a", "#8ac926",
    "#1982c4", "#c77dff", "#ff99c8"
];

let pieces = [];

function addPiece() {
    pieces.push({
        x: Math.random() * W,
        y: -10,
        speed: Math.random() * 4 + 2,
        size: Math.random() * 7 + 3,
        color: colors[Math.floor(Math.random() * colors.length)]
    });
}

function celebrate() {
    for (let i = 0; i < 120; i++) addPiece();
}

function animate() {
    ctx.clearRect(0, 0, W, H);

    pieces.forEach((p, i) => {
        p.y += p.speed;
        p.x += Math.sin(p.y / 20);

        ctx.fillStyle = p.color;
        ctx.fillRect(p.x, p.y, p.size, p.size);

        if (p.y > H + 10) pieces.splice(i, 1);
    });

    requestAnimationFrame(animate);
}

animate();

setInterval(() => {
    if (pieces.length < 40) addPiece();
}, 400);

// FLOATING HEARTS

function createHeart() {
    const heart = document.createElement("div");
    heart.className = "heart";
    heart.textContent = "♥";
    heart.style.left = Math.random() * 100 + "vw";
    heart.style.fontSize = Math.random() * 20 + 12 + "px";

    document.body.appendChild(heart);

    setTimeout(() => heart.remove(), 6000);
}

setInterval(createHeart, 700);

</script>

</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        query = parse_qs(urlparse(self.path).query)

        name = query.get("name", [DEFAULT_NAME])[0]

        # Safe text handling
        name = html.escape(name[:40])
        wish = html.escape(WISH[:150])

        body = PAGE.replace(
            "__NAME_JSON__", json.dumps(name)
        ).replace(
            "__WISH_JSON__", json.dumps(wish)
        )

        data = body.encode("utf-8")

        self.send_response(200)
        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()

        self.wfile.write(data)

    def log_message(self, *args):
        pass


if __name__ == "__main__":

    port = int(os.environ.get("PORT", 8000))

    server = HTTPServer(("0.0.0.0", port), Handler)

    print("=" * 40)
    print("  BIRTHDAY GIFT WEBSITE IS READY!")
    print(f"  Open: http://127.0.0.1:{port}")
    print("=" * 40)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()
