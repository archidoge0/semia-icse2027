---
name: my-fitness-claw
version: 1.4
description: Your personal nutrition sidekick. Log meals in plain natural language, track macros (P/C/F) automatically, and visualize your progress on a beautiful real-time dashboard. Includes AI-driven health insights, common food memory, and daily progress tracking—all controlled via chat.
requires:
  tools: [canvas, read, write, edit]
  paths: [nutrition/, canvas/, memory/]
---

# MyFitnessClaw

This skill manages your nutritional data and provides a visual dashboard for tracking macros using OpenClaw's native tools.

## Core Files (Workspace Root)

- `nutrition/daily_macros.json`: The structured log of daily intake.
- `nutrition/targets.json`: Daily nutritional goals (calories, protein, carbs, fats).
- `nutrition/insights.json`: AI-generated tips based on current progress.
- `nutrition/foods/common.md`: A reference list of frequently eaten foods and their macros.
- `canvas/index.html`: The visual dashboard for the OpenClaw Canvas.

## Workflow: Logging Food

When the user mentions eating something:
1. **Estimate Macros**: If the user doesn't provide them, estimate calories, protein, carbs, and fats. Check `nutrition/foods/common.md` first.
2. **Update Daily Log (Canonical)**: Update `nutrition/daily_macros.json`. This is the source of truth.
3. **Update Offline Mirror**: Update `canvas/offline_data.js` with the same data. 
   - Overwrite the file with: `window.__OFFLINE_DAILY_MACROS = [...]; window.__OFFLINE_TARGETS = {...}; window.__OFFLINE_INSIGHTS = {...};`
   - This ensures the dashboard works when opened via `file://` (offline/browser-first).
4. **Update Memory**: Log the meal in the agent's current daily memory file (e.g., `memory/YYYY-MM-DD.md`).
5. **Show Dashboard**: Use `canvas(action=present, url='assets/canvas/index.html')` to show the updated dashboard inside OpenClaw.
6. **Provide Browser Access**: After every log, provide the following message:
   > 📊 **View in your browser:**
   > - **Quick:** Open `skills/my-fitness-claw/assets/canvas/index.html` in your browser (uses offline mirror).
   > - **Full:** Run `python -m http.server 8000` from the workspace root and visit `http://localhost:8000/skills/my-fitness-claw/assets/canvas/index.html`.
7. **Generate Insights**: Analyze progress against goals in `nutrition/targets.json` and update `nutrition/insights.json`.

**Persistence Rules**:
- `nutrition/*.json`: Canonical storage.
- `canvas/offline_data.js`: Mirror for `file://` viewing only.
- **Do not** modify `canvas/index.html` during routine logging.

## Publishing Checklist (Public Safety)

Before publishing or sharing this skill:
1. **Sanitize Data**: Clear `nutrition/daily_macros.json` by setting it to `[]`.
2. **Sanitize Mirror**: Clear `canvas/offline_data.js` to match the empty state: `window.__OFFLINE_DAILY_MACROS = [];`.
3. **Check Insights**: Clear `nutrition/insights.json` or reset to template tips.
4. **Remove Personal Notes**: Scrub `nutrition/targets.json` and `memory/` of any sensitive info.
5. **Verify Assets**: Ensure no private images or documents are in the `assets/` folder.


## [Additional Markdown]

### README.md

# MyFitnessClaw 🌯📊

**MyFitnessClaw** turns your OpenClaw agent into a high-performance nutrition assistant. Stop using clunky apps to log your food—just tell your agent what you ate and let it handle the rest.

## Features
- **Natural Language Logging**: Just say "I had a big chicken gyros and a Tan drink" and the skill estimates the macros for you.
- **Real-Time Dashboard**: View your daily progress, macro distribution (Protein/Carbs/Fats), and history on a sleek, dark-mode canvas.
- **AI Insights**: Get personalized tips based on your daily targets and current progress.
- **Common Foods Memory**: The skill learns your favorite meals over time for instant, accurate logging.
- **Fully Local & Private**: Your data stays in your OpenClaw workspace.

## How to Use
1. **Set your targets**: Edit `nutrition/targets.json` to match your goals.
2. **Log a meal**: Type `I just ate [food name]` in the chat.
3. **View the Dashboard**: The dashboard will automatically pop up in your browser (Canvas) whenever you log a meal.
4. **Common Foods**: Ask the agent to "Add this to my common foods" to save a meal for later.

## Requirements
- OpenClaw `canvas` tool enabled.
- A hunger for progress. 🦾

### assets/nutrition/foods/common.md

# Common Foods Reference

| Food | Cal | Protein | Carbs | Fat | Note |
|------|-----|---------|-------|-----|------|

### nutrition/foods/common.md

# Common Foods Reference

| Food | Cal | Protein | Carbs | Fat | Note |
|------|-----|---------|-------|-----|------|


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "serg010101",
  "slug": "my-fitness-claw",
  "displayName": "My Fitness Claw",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1772016974990,
    "commit": "https://github.com/openclaw/skills/commit/b08369b5f7c2059c2230a5a3e7ed9f69eff8a54b"
  },
  "history": [
    {
      "version": "1.4.1",
      "publishedAt": 1771935616539,
      "commit": "https://github.com/openclaw/skills/commit/a03ab8d134c9ca3337abf8491d7d5f458e8b9e0e"
    },
    {
      "version": "1.3.1",
      "publishedAt": 1771590040171,
      "commit": "https://github.com/openclaw/skills/commit/b140f75f6ecafdf967a3dc65601ba9503acf3354"
    },
    {
      "version": "1.2.5",
      "publishedAt": 1771502367672,
      "commit": "https://github.com/openclaw/skills/commit/37d5a3f85e9e09901db8f8a5f5679ecd678d5a2f"
    },
    {
      "version": "1.2.2",
      "publishedAt": 1771491079815,
      "commit": "https://github.com/openclaw/skills/commit/f266a71be9c0c37fc173b695ccac410dd87e1ebb"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1771488622404,
      "commit": "https://github.com/openclaw/skills/commit/ff75939ac46a24169e4952658a40dd651d841f45"
    }
  ]
}
```

### assets/canvas/index.html

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Macro Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body { font-family: sans-serif; display: flex; justify-content: center; align-items: center; min-height: 100vh; margin: 0; background: #1a1a1a; color: white; padding: 20px; box-sizing: border-box; }
        .main-container { display: flex; width: 100%; max-width: 1100px; gap: 30px; align-items: flex-start; flex-direction: column; }
        
        /* Tabs Styling */
        .tabs-container { display: flex; gap: 10px; margin-bottom: 20px; width: 100%; }
        .tab-btn { background: #333; border: 1px solid #444; color: #888; padding: 10px 20px; border-radius: 8px; cursor: pointer; font-size: 0.9rem; transition: all 0.2s; }
        .tab-btn.active { background: #36A2EB; color: white; border-color: #36A2EB; }
        .tab-content { display: none; width: 100%; gap: 30px; }
        .tab-content.active { display: flex; }

        .chart-section { flex: 1.2; text-align: center; background: #2a2a2a; border-radius: 12px; padding: 30px; }
        .history-section { flex: 0.8; background: #2a2a2a; border-radius: 12px; padding: 25px; box-sizing: border-box; display: flex; flex-direction: column; gap: 20px; }
        .goals-section { padding: 18px; background: #1a1a1a; border-radius: 10px; font-size: 0.9rem; border: 1px solid #333; }
        .goal-bar { height: 10px; background: #333; border-radius: 5px; margin: 8px 0 18px 0; overflow: hidden; border: 1px solid #444; }
        .progress { height: 100%; background: #4caf50; transition: width 0.5s ease-out; }
        .progress.over { background: #f44336; }
        .progress.protein { background: #36A2EB; }
        h2 { margin: 0; font-size: 1rem; text-transform: uppercase; letter-spacing: 1px; color: #eee; border-bottom: 1px solid #444; padding-bottom: 10px; }
        h3 { color: #888; margin: 10px 0 25px 0; font-weight: normal; }
        
        .val { font-weight: bold; color: #fff; }
        canvas { max-width: 100%; height: auto !important; }
        .metric-header { display: flex; justify-content: space-between; align-items: baseline; }
        .metric-label { font-weight: bold; color: #aaa; }
        .metric-stats { font-size: 0.8rem; color: #666; }
        .metric-current { color: #fff; font-weight: bold; font-size: 0.9rem; }
        .insight-box { background: #1a1a2e; border: 1px solid #36A2EB; padding: 15px; border-radius: 10px; font-size: 0.85rem; color: #ccc; line-height: 1.4; }
        
        /* Meals Styling */
        .meal-item { background: #1a1a1a; padding: 12px; border-radius: 8px; border-left: 4px solid #36A2EB; display: flex; justify-content: space-between; align-items: center; }
        .meal-info { display: flex; flex-direction: column; gap: 2px; }
        .meal-name { font-weight: bold; color: #fff; font-size: 0.9rem; }
        .meal-meta { font-size: 0.75rem; color: #888; }
        .meal-macros { font-size: 0.8rem; color: #aaa; font-weight: bold; }
        .meal-category { font-size: 0.7rem; text-transform: uppercase; letter-spacing: 1px; color: #36A2EB; margin-bottom: 4px; font-weight: bold; }

        /* History Tab Redesign */
        .history-grid { display: grid; grid-template-columns: 1fr; gap: 12px; margin-top: 20px; }
        .history-card { background: #2a2a2a; border-radius: 12px; padding: 20px; border-left: 4px solid #444; display: flex; flex-direction: column; gap: 12px; border: 1px solid #333; }
        .history-card.today { border-left-color: #36A2EB; background: #242b36; border-color: #36A2EB; }
        .history-card-header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #444; padding-bottom: 10px; }
        .history-date { font-weight: bold; color: #fff; font-size: 1rem; }
        .history-kcal { color: #36A2EB; font-weight: bold; font-size: 1.1rem; }
        .history-macros-row { display: flex; gap: 20px; }
        .h-macro { display: flex; flex-direction: column; gap: 4px; }
        .h-macro-label { font-size: 0.7rem; color: #888; text-transform: uppercase; letter-spacing: 0.5px; }
        .h-macro-val { font-size: 0.9rem; color: #eee; font-weight: bold; }

        .error-state { color: #f44336; padding: 20px; text-align: center; }
        .empty-state-msg { color: #888; font-style: italic; margin-top: 20px; text-align: center; width: 100%; }
        
        @media (max-width: 800px) {
            .tab-content.active { flex-direction: column; }
        }
    </style>
</head>
<body>
    <div id="dashboard" class="main-container" style="display:none">
        <div class="tabs-container">
            <button class="tab-btn active" onclick="showTab('daily-tab', this)">Today</button>
            <button class="tab-btn" onclick="showTab('history-tab', this)">7-Day History</button>
        </div>

        <div id="daily-tab" class="tab-content active">
            <div class="history-section">
                <div class="goals-section">
                    <h2>Daily Goals</h2>
                    <div id="goalBars" style="margin-top:15px"></div>
                </div>

                <div class="insight-box">
                    <h2 style="border-bottom: none; color: #36A2EB; margin-bottom: 10px; font-size: 0.9rem;">Insights & Tips</h2>
                    <div id="recommendations">Log your first meal to see AI insights!</div>
                </div>

                <div id="todayMealsSection" style="margin-top: 10px;">
                    <h2>Today's Log</h2>
                    <div id="mealsContainer" style="display: flex; flex-direction: column; gap: 10px; margin-top: 15px;">
                        <div class="empty-state-msg" style="margin: 0; font-size: 0.8rem;">No meals logged yet.</div>
                    </div>
                </div>
            </div>
            
            <div class="chart-section">
                <h2 id="headerDate">Macro Distribution</h2>
                <h3 id="totalCalories">Loading Data...</h3>
                <div style="position: relative; margin: auto;">
                    <canvas id="macroChart"></canvas>
                </div>
            </div>
        </div>

        <div id="history-tab" class="tab-content">
            <div class="chart-section" style="flex: 1; text-align: left;">
                <h2>7-Day History</h2>
                <div id="historyGrid" class="history-grid">
                    <!-- Cards injected here -->
                </div>
            </div>
        </div>
        
        <div id="emptyMsg" class="empty-state-msg" style="display:none">
            No logs found for today. Start by logging a meal!
        </div>
    </div>
    
    <div id="loader" class="error-state">Loading your nutritional data...</div>

    <script src="./offline_data.js"></script>

    <script>
        // --- DATA LOADERS ---
        async function init() {
            let data = window.__OFFLINE_DAILY_MACROS || [];
            let goals = window.__OFFLINE_TARGETS || { daily_goals: { calories: 2000, protein: 150, carbs: 200, fats: 70 } };
            let insights = window.__OFFLINE_INSIGHTS || null;

            try {
                const [dRes, gRes, iRes] = await Promise.all([
                    fetch('../nutrition/daily_macros.json?v=' + Date.now()),
                    fetch('../nutrition/targets.json?v=' + Date.now()),
                    fetch('../nutrition/insights.json?v=' + Date.now())
                ]);
                
                if (dRes.ok) data = await dRes.json();
                if (gRes.ok) goals = await gRes.json();
                if (iRes.ok) insights = await iRes.json();
            } catch (e) { 
                console.warn("Fetch failed (likely file:// or network), using offline fallback.", e);
            }
            
            renderUI(data, goals, insights);
        }

        function showTab(tabId, btn) {
            document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
            document.querySelectorAll('.tab-btn').forEach(el => el.classList.remove('active'));
            document.getElementById(tabId).classList.add('active');
            if (btn) btn.classList.add('active');
        }

        function getMealCategory(timeStr) {
            if (!timeStr) return "Snack";
            const hour = parseInt(timeStr.split(':')[0]);
            if (hour >= 5 && hour < 11) return "Breakfast";
            if (hour >= 11 && hour < 17) return "Lunch";
            if (hour >= 17 && hour < 23) return "Dinner";
            return "Late Snack";
        }

        function renderUI(data, goalsJson, insights) {
            document.getElementById('loader').style.display = 'none';
            document.getElementById('dashboard').style.display = 'flex';

            const goals = (goalsJson && goalsJson.daily_goals) ? goalsJson.daily_goals : { calories: 2000, protein: 150, carbs: 200, fats: 70 };
            
            const isEmpty = !data || data.length === 0;
            const todayStr = new Date().toISOString().split('T')[0];
            const latest = isEmpty ? { date: todayStr, calories: 0, protein: 0, carbs: 0, fats: 0 } : data[data.length - 1];
            
            if (isEmpty) {
                document.getElementById('emptyMsg').style.display = 'block';
            }

            const curP = latest.protein ?? latest.prot ?? 0;
            const curC = latest.carbs ?? latest.carb ?? 0;
            const curF = latest.fats ?? latest.fat ?? 0;
            const curCal = latest.calories ?? latest.cal ?? 0;

            document.getElementById('headerDate').innerText = `Macro Distribution - ${latest.date}`;
            document.getElementById('totalCalories').innerText = `Current: ${Math.round(curCal)} / Target: ${goals.calories} kcal`;

            // History Grid
            const historyGrid = document.getElementById('historyGrid');
            historyGrid.innerHTML = '';
            
            if (!isEmpty) {
                data.slice(-7).reverse().forEach(entry => {
                    const isToday = entry.date === todayStr;
                    const card = document.createElement('div');
                    card.className = `history-card ${isToday ? 'today' : ''}`;
                    
                    const header = document.createElement('div');
                    header.className = 'history-card-header';
                    
                    const date = document.createElement('div');
                    date.className = 'history-date';
                    date.textContent = isToday ? "Today (" + entry.date.split('-').slice(1).join('/') + ")" : entry.date.split('-').slice(1).join('/');
                    
                    const kcal = document.createElement('div');
                    kcal.className = 'history-kcal';
                    kcal.textContent = `${Math.round(entry.calories ?? 0)} kcal`;
                    
                    header.appendChild(date);
                    header.appendChild(kcal);
                    
                    const macrosRow = document.createElement('div');
                    macrosRow.className = 'history-macros-row';
                    
                    const addMacro = (lbl, val) => {
                        const m = document.createElement('div');
                        m.className = 'h-macro';
                        const l = document.createElement('div');
                        l.className = 'h-macro-label';
                        l.textContent = lbl;
                        const v = document.createElement('div');
                        v.className = 'h-macro-val';
                        v.textContent = `${Math.round(val)}g`;
                        m.appendChild(l);
                        m.appendChild(v);
                        return m;
                    };
                    
                    macrosRow.appendChild(addMacro('Protein', entry.protein ?? 0));
                    macrosRow.appendChild(addMacro('Carbs', entry.carbs ?? 0));
                    macrosRow.appendChild(addMacro('Fats', entry.fats ?? entry.fat ?? 0));
                    
                    card.appendChild(header);
                    card.appendChild(macrosRow);
                    historyGrid.appendChild(card);
                });
            }

            // Insights
            const recs = document.getElementById('recommendations');
            recs.textContent = '';
            if (insights && insights.tips && Array.isArray(insights.tips)) {
                insights.tips.forEach(t => {
                    const tipDiv = document.createElement('div');
                    tipDiv.style.marginBottom = '8px';
                    tipDiv.textContent = t;
                    recs.appendChild(tipDiv);
                });
            } else {
                recs.textContent = 'Log your first meal to see AI insights!';
            }

            // Goal Bars
            const goalBars = document.getElementById('goalBars');
            goalBars.innerHTML = '';
            const metrics = [
                { label: 'Calories', current: curCal, target: goals.calories, class: '' },
                { label: 'Protein', current: curP, target: goals.protein, class: 'protein' },
                { label: 'Carbs', current: curC, target: goals.carbs, class: '' },
                { label: 'Fats', current: curF, target: goals.fats, class: '' }
            ];

            metrics.forEach(m => {
                const targetVal = m.target || 1; 
                const pct = (m.current / targetVal) * 100;
                const isOver = m.current > targetVal && m.label !== 'Protein' && m.label !== 'Calories';
                
                const container = document.createElement('div');
                const header = document.createElement('div');
                header.className = 'metric-header';
                const label = document.createElement('div');
                label.className = 'metric-label';
                label.textContent = m.label;
                const stats = document.createElement('div');
                stats.className = 'metric-stats';
                const currentSpan = document.createElement('span');
                currentSpan.className = 'metric-current';
                currentSpan.textContent = Math.round(m.current);
                stats.appendChild(currentSpan);
                stats.appendChild(document.createTextNode(` / ${m.target}${m.label === 'Calories' ? '' : 'g'}`));
                header.appendChild(label);
                header.appendChild(stats);
                const bar = document.createElement('div');
                bar.className = 'goal-bar';
                const progress = document.createElement('div');
                progress.className = `progress ${m.class} ${isOver ? 'over' : ''}`;
                progress.style.width = `${Math.min(pct, 100)}%`;
                bar.appendChild(progress);
                container.appendChild(header);
                container.appendChild(bar);
                goalBars.appendChild(container);
            });

            // Today's Meals List
            const mealsContainer = document.getElementById('mealsContainer');
            mealsContainer.textContent = '';
            
            if (latest.meals && latest.meals.length > 0) {
                latest.meals.forEach(meal => {
                    const mealDiv = document.createElement('div');
                    mealDiv.className = 'meal-item';
                    const infoDiv = document.createElement('div');
                    infoDiv.className = 'meal-info';
                    const cat = document.createElement('div');
                    cat.className = 'meal-category';
                    cat.textContent = getMealCategory(meal.time);
                    const name = document.createElement('div');
                    name.className = 'meal-name';
                    name.textContent = meal.name;
                    const meta = document.createElement('div');
                    meta.className = 'meal-meta';
                    meta.textContent = `${meal.time || '--:--'} • ${Math.round(meal.calories ?? 0)} kcal`;
                    infoDiv.appendChild(cat);
                    infoDiv.appendChild(name);
                    infoDiv.appendChild(meta);
                    const macros = document.createElement('div');
                    macros.className = 'meal-macros';
                    macros.textContent = `${Math.round(meal.protein ?? 0)}P / ${Math.round(meal.carbs ?? 0)}C / ${Math.round(meal.fats ?? 0)}F`;
                    mealDiv.appendChild(infoDiv);
                    mealDiv.appendChild(macros);
                    mealsContainer.appendChild(mealDiv);
                });
            } else {
                const empty = document.createElement('div');
                empty.className = 'empty-state-msg';
                empty.textContent = 'No meals logged yet today.';
                mealsContainer.appendChild(empty);
            }

            // Pie Chart
            const ctx = document.getElementById('macroChart').getContext('2d');
            new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: [`Protein (${Math.round(curP)}g)`, `Carbs (${Math.round(curC)}g)`, `Fats (${Math.round(curF)}g)`],
                    datasets: [{
                        data: [curP, curC, curF],
                        backgroundColor: ['#36A2EB', '#FFCE56', '#FF6384'],
                        borderColor: '#2a2a2a',
                        borderWidth: 4,
                        hoverOffset: 15
                    }]
                },
                options: {
                    cutout: '65%',
                    responsive: true,
                    plugins: {
                        legend: { position: 'bottom', labels: { color: '#aaa', padding: 20, font: { size: 12 } } }
                    }
                }
            });
        }

        init();
    </script>
</body>
</html>
```

### assets/canvas/offline_data.js

```javascript
window.__OFFLINE_DAILY_MACROS = [];
window.__OFFLINE_TARGETS = {
  "daily_goals": {
    "calories": 2000,
    "protein": 150,
    "carbs": 200,
    "fats": 70
  }
};
window.__OFFLINE_INSIGHTS = {
  "tips": ["Log your first meal to see AI insights!"]
};
```

### assets/nutrition/daily_macros.json

```json
[]
```

### assets/nutrition/daily_macros.sample.json

```json
[
  {
    "date": "2026-02-24",
    "calories": 1850,
    "protein": 140,
    "carbs": 180,
    "fats": 65,
    "meals": [
      {
        "time": "09:00",
        "name": "Oatmeal with Blueberries",
        "calories": 350,
        "protein": 10,
        "carbs": 60,
        "fats": 5
      }
    ]
  }
]
```

### assets/nutrition/insights.json

```json
{
  "date": "2026-02-25",
  "insights": ["Added morning routine."],
  "tips": ["Your morning routine is logged. Good balance of fats and carbs to start."]
}
```

### assets/nutrition/targets.json

```json
{
  "daily_goals": {
    "calories": 2000,
    "protein": 150,
    "carbs": 200,
    "fats": 70
  },
  "focus": [],
  "notes": "Default goals. Update these to match your personal targets."
}
```

### assets/nutrition/targets.sample.json

```json
{
  "daily_goals": {
    "calories": 2000,
    "protein": 150,
    "carbs": 200,
    "fats": 70
  },
  "focus": ["Maintenance", "High Protein"],
  "notes": "Template goals. Adjust to your specific needs."
}
```

### canvas/index.html

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Macro Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body { font-family: sans-serif; display: flex; flex-direction: column; align-items: center; min-height: 100vh; margin: 0; background: #1a1a1a; color: white; padding: 20px; box-sizing: border-box; }
        .tabs { display: flex; gap: 10px; margin-bottom: 20px; width: 100%; max-width: 1100px; }
        .tab-btn { background: #333; border: none; color: #888; padding: 10px 20px; border-radius: 5px; cursor: pointer; font-size: 0.9rem; transition: all 0.2s; }
        .tab-btn.active { background: #36A2EB; color: white; }
        .tab-content { display: none; width: 100%; max-width: 1100px; gap: 30px; align-items: flex-start; }
        .tab-content.active { display: flex; }
        .main-container { width: 100%; max-width: 1100px; gap: 30px; align-items: flex-start; }
        .chart-section { flex: 1.2; text-align: center; background: #2a2a2a; border-radius: 12px; padding: 30px; }
        .history-section { flex: 0.8; background: #2a2a2a; border-radius: 12px; padding: 25px; box-sizing: border-box; display: flex; flex-direction: column; gap: 20px; }
        .goals-section { padding: 18px; background: #1a1a1a; border-radius: 10px; font-size: 0.9rem; border: 1px solid #333; }
        .goal-bar { height: 10px; background: #333; border-radius: 5px; margin: 8px 0 18px 0; overflow: hidden; border: 1px solid #444; }
        .progress { height: 100%; background: #4caf50; transition: width 0.5s ease-out; }
        .progress.over { background: #f44336; }
        .progress.protein { background: #36A2EB; }
        h2 { margin: 0; font-size: 1rem; text-transform: uppercase; letter-spacing: 1px; color: #eee; border-bottom: 1px solid #444; padding-bottom: 10px; }
        h3 { color: #888; margin: 10px 0 25px 0; font-weight: normal; }
        table { width: 100%; border-collapse: collapse; font-size: 0.85rem; }
        th { text-align: left; color: #666; padding: 12px 8px; border-bottom: 1px solid #444; text-transform: uppercase; font-size: 0.75rem; }
        td { padding: 10px 8px; border-bottom: 1px solid #333; color: #ccc; }
        .val { font-weight: bold; color: #fff; }
        canvas { max-width: 100%; height: auto !important; }
        .metric-header { display: flex; justify-content: space-between; align-items: baseline; }
        .metric-label { font-weight: bold; color: #aaa; }
        .metric-stats { font-size: 0.8rem; color: #666; }
        .metric-current { color: #fff; font-weight: bold; font-size: 0.9rem; }
        .insight-box { background: #1a1a2e; border: 1px solid #36A2EB; padding: 15px; border-radius: 10px; font-size: 0.85rem; color: #ccc; line-height: 1.4; }
        .error-state { color: #f44336; padding: 20px; text-align: center; }
        .log-entry { background: #2a2a2a; border-radius: 10px; padding: 15px; margin-bottom: 10px; border-left: 4px solid #36A2EB; }
        .log-time { color: #888; font-size: 0.8rem; margin-bottom: 5px; }
        .log-food { font-weight: bold; font-size: 1rem; }
        .log-macros { color: #aaa; font-size: 0.85rem; margin-top: 5px; }
    </style>
</head>
<body>
    <div class="tabs" id="tabs" style="display:none">
        <button class="tab-btn active" onclick="showTab('dashboard-tab')">Overview</button>
        <button class="tab-btn" onclick="showTab('log-tab')">Today's Log</button>
    </div>

    <div id="dashboard-tab" class="tab-content active">
        <div class="history-section">
            <div class="table-container">
                <h2>Last 7 Days</h2>
                <table id="historyTable">
                    <thead>
                        <tr>
                            <th>Date</th>
                            <th>Kcal</th>
                            <th>P / C / F</th>
                        </tr>
                    </thead>
                    <tbody></tbody>
                </table>
            </div>

            <div class="goals-section">
                <h2>Daily Goals</h2>
                <div id="goalBars" style="margin-top:15px"></div>
            </div>

            <div class="insight-box">
                <h2 style="border-bottom: none; color: #36A2EB; margin-bottom: 10px; font-size: 0.9rem;">Insights & Tips</h2>
                <div id="recommendations">Log your first meal to see AI insights!</div>
            </div>
        </div>
        
        <div class="chart-section">
            <h2 id="headerDate">Macro Distribution</h2>
            <h3 id="totalCalories">Loading Data...</h3>
            <div style="position: relative; margin: auto;">
                <canvas id="macroChart"></canvas>
            </div>
        </div>
    </div>

    <div id="log-tab" class="tab-content">
        <div class="history-section" style="flex: 1;">
            <h2>What I've Eaten Today</h2>
            <div id="dailyLogContent" style="margin-top: 15px;"></div>
        </div>
    </div>

    <div id="loader" class="error-state">Loading your nutritional data...</div>

    <script>
        function showTab(tabId) {
            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            document.getElementById(tabId).classList.add('active');
            event.target.classList.add('active');
        }
        // --- EMBEDDED DATA START ---
        const fallbackData = [
  {
    "date": "2026-01-01",
    "calories": 0,
    "protein": 0,
    "carbs": 0,
    "fats": 0,
    "meals": []
  }
];
        const fallbackGoals = {
  "daily_goals": {
    "calories": 2000,
    "protein": 150,
    "carbs": 200,
    "fats": 70
  },
  "focus": [],
  "notes": "Default goals. Update these to match your personal targets."
};
        const fallbackInsights = {
  "date": "2026-01-01",
  "insights": [
    "Log your first meal to see AI insights!"
  ],
  "tips": [
    "Consistency is key! Try to log your meals as you eat them."
  ]
};
        // --- EMBEDDED DATA END ---

        function renderUI(data, goalsJson, insights) {
            if (!data || data.length === 0) return;
            
            document.getElementById('loader').style.display = 'none';
            document.getElementById('tabs').style.display = 'flex';
            document.getElementById('dashboard-tab').classList.add('active');

            const goals = goalsJson.daily_goals;
            const latest = data[data.length - 1];
            document.getElementById('headerDate').innerText = `Macro Distribution - ${latest.date}`;
            document.getElementById('totalCalories').innerText = `Current: ${Math.round(latest.calories)} / Target: ${goals.calories} kcal`;

            // Today's Log
            const logContent = document.getElementById('dailyLogContent');
            logContent.innerHTML = '';
            if (latest.meals && latest.meals.length > 0) {
                const categories = {
                    "Breakfast": [],
                    "Lunch": [],
                    "Dinner": [],
                    "Snacks": []
                };

                latest.meals.forEach(meal => {
                    const localTime = new Date(new Date(meal.timestamp).toLocaleString('en-US', { timeZone: 'Asia/Yerevan' }));
                    const hour = localTime.getHours();
                    let category = "Snacks";
                    if (hour >= 6 && hour < 12) category = "Breakfast";
                    else if (hour >= 13 && hour < 15) category = "Lunch";
                    else if (hour >= 19) category = "Dinner";
                    
                    categories[category].push(meal);
                });

                Object.keys(categories).forEach(cat => {
                    if (categories[cat].length > 0) {
                        logContent.innerHTML += `<h3 style="color: #36A2EB; margin: 20px 0 10px 0; font-size: 0.9rem; text-transform: uppercase;">${cat}</h3>`;
                        categories[cat].forEach(meal => {
                            const time = new Date(meal.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Yerevan' });
                            logContent.innerHTML += `
                                <div class="log-entry">
                                    <div class="log-time">${time}</div>
                                    <div class="log-food">${meal.food}</div>
                                    <div class="log-macros">${Math.round(meal.calories)} kcal | P: ${meal.protein}g | C: ${meal.carbs}g | F: ${meal.fat}g</div>
                                </div>
                            `;
                        });
                    }
                });
            } else {
                logContent.innerHTML = '<div style="color: #666; text-align: center; padding: 20px;">No meals logged yet today.</div>';
            }

            // Table
            const tableBody = document.querySelector('#historyTable tbody');
            tableBody.innerHTML = '';
            data.slice(-7).reverse().forEach(entry => {
                const row = `<tr>
                    <td>${entry.date.split('-').slice(1).join('/')}</td>
                    <td class="val">${Math.round(entry.calories)}</td>
                    <td>${Math.round(entry.protein)} / ${Math.round(entry.carbs)} / ${Math.round(entry.fats)}</td>
                </tr>`;
                tableBody.innerHTML += row;
            });

            // Insights
            const recs = document.getElementById('recommendations');
            recs.innerText = '';
            if (insights && insights.tips && Array.isArray(insights.tips)) {
                insights.tips.forEach(t => {
                    const tipDiv = document.createElement('div');
                    tipDiv.style.marginBottom = '8px';
                    tipDiv.textContent = t;
                    recs.appendChild(tipDiv);
                });
            } else {
                recs.innerHTML = 'Log your first meal to see AI insights!';
            }

            // Goal Bars
            const goalBars = document.getElementById('goalBars');
            goalBars.innerHTML = '';
            const metrics = [
                { label: 'Calories', current: latest.calories, target: goals.calories, class: '' },
                { label: 'Protein', current: latest.protein, target: goals.protein, class: 'protein' },
                { label: 'Carbs', current: latest.carbs, target: goals.carbs, class: '' },
                { label: 'Fats', current: latest.fats, target: goals.fats, class: '' }
            ];

            metrics.forEach(m => {
                const pct = (m.current / m.target) * 100;
                const isOver = m.current > m.target && m.label !== 'Protein' && m.label !== 'Calories';
                goalBars.innerHTML += `
                    <div class="metric-header">
                        <span class="metric-label">${m.label}</span>
                        <span class="metric-stats">
                            <span class="metric-current">${Math.round(m.current)}</span> / ${m.target}${m.label === 'Calories' ? '' : 'g'}
                        </span>
                    </div>
                    <div class="goal-bar">
                        <div class="progress ${m.class} ${isOver ? 'over' : ''}" style="width: ${Math.min(pct, 100)}%"></div>
                    </div>
                `;
            });

            // Pie Chart
            const ctx = document.getElementById('macroChart').getContext('2d');
            new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: [`Protein (${Math.round(latest.protein)}g)`, `Carbs (${Math.round(latest.carbs)}g)`, `Fats (${Math.round(latest.fats)}g)`],
                    datasets: [{
                        data: [latest.protein, latest.carbs, latest.fats],
                        backgroundColor: ['#36A2EB', '#FFCE56', '#FF6384'],
                        borderColor: '#2a2a2a',
                        borderWidth: 4,
                        hoverOffset: 15
                    }]
                },
                options: {
                    cutout: '65%',
                    responsive: true,
                    plugins: {
                        legend: { position: 'bottom', labels: { color: '#aaa', padding: 20, font: { size: 12 } } }
                    }
                }
            });
        }

        async function init() {
            try {
                const [dRes, gRes, iRes] = await Promise.all([
                    fetch('../nutrition/daily_macros.json?v=' + Date.now()),
                    fetch('../nutrition/targets.json?v=' + Date.now()),
                    fetch('../nutrition/insights.json?v=' + Date.now())
                ]);
                
                if (dRes.ok && gRes.ok) {
                    const data = await dRes.json();
                    const goals = await gRes.json();
                    const insights = iRes.ok ? await iRes.json() : null;
                    renderUI(data, goals, insights);
                } else {
                    renderUI(fallbackData, fallbackGoals, fallbackInsights);
                }
            } catch (e) { 
                renderUI(fallbackData, fallbackGoals, fallbackInsights);
            }
        }
        init();
    </script>
</body>
</html>
```

### nutrition/daily_macros.json

```json
[
  {
    "date": "2026-01-01",
    "calories": 0,
    "protein": 0,
    "carbs": 0,
    "fats": 0,
    "meals": []
  }
]
```

### nutrition/insights.json

```json
{
  "date": "2026-01-01",
  "insights": [
    "Log your first meal to see AI insights!"
  ],
  "tips": [
    "Consistency is key! Try to log your meals as you eat them."
  ]
}
```

### nutrition/targets.json

```json
{
  "daily_goals": {
    "calories": 2000,
    "protein": 150,
    "carbs": 200,
    "fats": 70
  },
  "focus": [],
  "notes": "Default goals. Update these to match your personal targets."
}
```

