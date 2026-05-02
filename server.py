from http.server import HTTPServer, BaseHTTPRequestHandler

HTML = b"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Snake</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { background: #1a1a2e; display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100vh; font-family: monospace; color: #eee; }
  h1 { font-size: 2rem; margin-bottom: 12px; color: #4ecca3; letter-spacing: 4px; }
  #info { margin-bottom: 12px; font-size: 1rem; color: #aaa; }
  canvas { border: 2px solid #4ecca3; background: #16213e; }
  #score { margin-top: 12px; font-size: 1.2rem; }
  #msg { margin-top: 10px; font-size: 1rem; color: #f7d794; min-height: 1.4em; }
</style>
</head>
<body>
<h1>SNAKE</h1>
<div id="info">Arrow keys or WASD to move &nbsp;|&nbsp; Space to pause &nbsp;|&nbsp; R to restart</div>
<canvas id="c" width="400" height="400"></canvas>
<div id="score">Score: <span id="sc">0</span> &nbsp; Best: <span id="best">0</span></div>
<div id="msg">Press any arrow key to start</div>
<script>
const COLS = 20, ROWS = 20, CELL = 20;
const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');
const scEl = document.getElementById('sc');
const bestEl = document.getElementById('best');
const msgEl = document.getElementById('msg');

let snake, dir, next, foods, superFood, pendingGrowth, score, best = 0, loop, started, dead, paused;

function init() {
  snake = [{x:10,y:10},{x:9,y:10},{x:8,y:10}];
  dir = {x:1, y:0};
  next = {x:1, y:0};
  score = 0;
  started = false;
  dead = false;
  paused = false;
  scEl.textContent = 0;
  msgEl.textContent = 'Press any arrow key to start';
  foods = [];
  superFood = null;
  pendingGrowth = 0;
  placeFood(); placeFood();
  clearInterval(loop);
  draw();
}

function placeFood() {
  let pos;
  do {
    pos = {x: Math.floor(Math.random()*COLS), y: Math.floor(Math.random()*ROWS)};
  } while (snake.some(s => s.x===pos.x && s.y===pos.y) ||
           foods.some(f => f.x===pos.x && f.y===pos.y) ||
           (superFood && superFood.x===pos.x && superFood.y===pos.y));
  foods.push(pos);
}

function spawnSuperFood() {
  let pos;
  let tries = 0;
  do {
    pos = {x: Math.floor(Math.random()*COLS), y: Math.floor(Math.random()*ROWS)};
    tries++;
  } while (tries < 100 && (
    snake.some(s => s.x===pos.x && s.y===pos.y) ||
    foods.some(f => f.x===pos.x && f.y===pos.y)));
  superFood = {x: pos.x, y: pos.y, ttl: 80};
}

function step() {
  dir = next;
  const head = {
    x: (snake[0].x + dir.x + COLS) % COLS,
    y: (snake[0].y + dir.y + ROWS) % ROWS
  };

  if (snake.some(s => s.x===head.x && s.y===head.y)) {
    dead = true;
    clearInterval(loop);
    if (score > best) { best = score; bestEl.textContent = best; }
    msgEl.textContent = 'Game over! Press R to restart';
    draw();
    return;
  }

  // randomly spawn super food
  if (!superFood && Math.random() < 0.03) spawnSuperFood();

  // tick super food TTL
  if (superFood) {
    superFood.ttl--;
    if (superFood.ttl <= 0) superFood = null;
  }

  snake.unshift(head);
  const eaten = foods.findIndex(f => f.x===head.x && f.y===head.y);
  if (eaten !== -1) {
    pendingGrowth += 1;
    score++;
    scEl.textContent = score;
    foods.splice(eaten, 1);
    placeFood();
  } else if (superFood && head.x===superFood.x && head.y===superFood.y) {
    pendingGrowth += 2;
    score += 2;
    scEl.textContent = score;
    superFood = null;
  }

  if (pendingGrowth > 0) {
    pendingGrowth--;
  } else {
    snake.pop();
  }
  draw();
}

function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  // grid dots
  ctx.fillStyle = '#1e2d50';
  for (let x = 0; x < COLS; x++)
    for (let y = 0; y < ROWS; y++) {
      ctx.beginPath();
      ctx.arc(x*CELL+CELL/2, y*CELL+CELL/2, 1, 0, Math.PI*2);
      ctx.fill();
    }

  // food
  foods.forEach(food => {
    ctx.fillStyle = '#ff6b6b';
    ctx.shadowColor = '#ff6b6b';
    ctx.shadowBlur = 10;
    ctx.beginPath();
    ctx.arc(food.x*CELL+CELL/2, food.y*CELL+CELL/2, CELL/2-2, 0, Math.PI*2);
    ctx.fill();
    ctx.shadowBlur = 0;
  });

  // super food
  if (superFood) {
    const pulse = 0.7 + 0.3 * Math.sin(Date.now() / 200);
    ctx.fillStyle = '#ffd700';
    ctx.shadowColor = '#ffd700';
    ctx.shadowBlur = 18 * pulse;
    drawStar(superFood.x*CELL+CELL/2, superFood.y*CELL+CELL/2, (CELL/2-1)*pulse, 5, (CELL/4)*pulse);
    ctx.shadowBlur = 0;
  }

  // snake
  snake.forEach((s, i) => {
    const t = 1 - i / snake.length;
    ctx.fillStyle = i === 0 ? '#4ecca3' : `hsl(162,${60+t*40}%,${30+t*30}%)`;
    ctx.shadowColor = i === 0 ? '#4ecca3' : 'transparent';
    ctx.shadowBlur = i === 0 ? 8 : 0;
    roundRect(s.x*CELL+1, s.y*CELL+1, CELL-2, CELL-2, 4);
    ctx.shadowBlur = 0;

    if (i === 0) {
      ctx.fillStyle = '#1a1a2e';
      const ex = dir.y !== 0 ? [4,12] : [dir.x>0?12:4, dir.x>0?12:4];
      const ey = dir.x !== 0 ? [4,12] : [dir.y>0?12:4, dir.y>0?12:4];
      ctx.beginPath(); ctx.arc(s.x*CELL+ex[0], s.y*CELL+ey[0], 2, 0, Math.PI*2); ctx.fill();
      ctx.beginPath(); ctx.arc(s.x*CELL+ex[1], s.y*CELL+ey[1], 2, 0, Math.PI*2); ctx.fill();
    }
  });

  if (dead) {
    ctx.fillStyle = 'rgba(0,0,0,0.45)';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  }
  if (paused) {
    ctx.fillStyle = 'rgba(0,0,0,0.45)';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = '#f7d794';
    ctx.font = 'bold 28px monospace';
    ctx.textAlign = 'center';
    ctx.fillText('PAUSED', canvas.width/2, canvas.height/2);
    ctx.textAlign = 'left';
  }
}

// re-draw every animation frame so super food pulse animates smoothly
function animate() {
  if (started && !dead && !paused && superFood) draw();
  requestAnimationFrame(animate);
}
requestAnimationFrame(animate);

function drawStar(cx, cy, outer, points, inner) {
  ctx.beginPath();
  for (let i = 0; i < points * 2; i++) {
    const angle = (i * Math.PI / points) - Math.PI / 2;
    const r = i % 2 === 0 ? outer : inner;
    i === 0 ? ctx.moveTo(cx + Math.cos(angle)*r, cy + Math.sin(angle)*r)
            : ctx.lineTo(cx + Math.cos(angle)*r, cy + Math.sin(angle)*r);
  }
  ctx.closePath();
  ctx.fill();
}

function roundRect(x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x+r, y); ctx.lineTo(x+w-r, y);
  ctx.quadraticCurveTo(x+w, y, x+w, y+r);
  ctx.lineTo(x+w, y+h-r);
  ctx.quadraticCurveTo(x+w, y+h, x+w-r, y+h);
  ctx.lineTo(x+r, y+h);
  ctx.quadraticCurveTo(x, y+h, x, y+h-r);
  ctx.lineTo(x, y+r);
  ctx.quadraticCurveTo(x, y, x+r, y);
  ctx.closePath();
  ctx.fill();
}

const DIRS = {
  ArrowUp:{x:0,y:-1}, ArrowDown:{x:0,y:1}, ArrowLeft:{x:-1,y:0}, ArrowRight:{x:1,y:0},
  w:{x:0,y:-1}, s:{x:0,y:1}, a:{x:-1,y:0}, d:{x:1,y:0}
};

document.addEventListener('keydown', e => {
  if (e.key === 'r' || e.key === 'R') { init(); return; }
  if (e.key === ' ') {
    e.preventDefault();
    if (!started || dead) return;
    paused = !paused;
    if (paused) {
      clearInterval(loop);
      msgEl.textContent = 'Paused - Space to resume';
      draw();
    } else {
      msgEl.textContent = '';
      loop = setInterval(step, 120);
    }
    return;
  }
  const d = DIRS[e.key];
  if (!d) return;
  e.preventDefault();
  if (d.x === -dir.x && d.y === -dir.y) return;
  next = d;
  if (!started && !dead) {
    started = true;
    msgEl.textContent = '';
    loop = setInterval(step, 120);
  }
});

init();
</script>
</body>
</html>
"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html')
        self.end_headers()
        self.wfile.write(HTML)

    def log_message(self, *_):
        pass

if __name__ == '__main__':
    port = 8000
    print(f'Snake running at http://localhost:{port}  (Ctrl+C to stop)')
    HTTPServer(('', port), Handler).serve_forever()
