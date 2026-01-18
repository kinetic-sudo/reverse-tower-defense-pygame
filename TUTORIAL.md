# 🎓 Reverse Tower Defense: Complete Tutorial

## ⚠️ IMPORTANT: This is REVERSE Tower Defense!

**You WANT monsters to reach the goal - that's how you WIN!**

- ✅ **GOAL:** Get monsters from spawn (green) to goal (blue)
- ❌ **NOT:** Stop monsters from reaching the end

You are the **ATTACKER**, not the defender!

---

## 📖 Step-by-Step Tutorial

### Step 1: Understanding the Concept

**Traditional Tower Defense:**
- You build towers
- You stop enemies from reaching the end
- Enemies are bad

**Reverse Tower Defense (This Game):**
- Enemy towers are already built
- You deploy monsters to attack
- You WANT monsters to reach the goal
- Monsters are YOUR units

---

### Step 2: The Game Board

When you start, you'll see:

```
🟢 SPAWN POINT (Green Square)
   ↓
   [Path with obstacles]
   ↓
🔴 ENEMY TOWERS (Red)
   ↓
   [More path]
   ↓
🔵 GOAL POINT (Blue Square)
```

**Key Elements:**
- **Green Square** = Where YOUR monsters start
- **Blue Square** = Where YOUR monsters need to go (WIN condition!)
- **Red Towers** = Enemy defenses (they shoot at YOUR monsters)
- **Gray Blocks** = Obstacles (block movement)
- **Gray Lines** = Path monsters follow automatically

---

### Step 3: How to Deploy Monsters

You have **TWO ways** to deploy monsters:

#### Method 1: Manual Deployment (Right Panel)
1. Look at the right side of the screen
2. You'll see buttons for 5 monster types:
   - Speed (30 DNA)
   - Tank (50 DNA)
   - Swarm (20 DNA)
   - Stealth (40 DNA)
   - Flying (35 DNA)
3. **Click a button** to instantly spawn that monster
4. Costs DNA (your currency)
5. Monster appears at spawn point and starts moving

#### Method 2: Wave System
1. **Press SPACE** to start a wave
2. Monsters spawn automatically (1 per second)
3. **FREE** - doesn't cost DNA
4. Uses evolved monsters from previous waves
5. Wave size increases: 5 + (wave_number × 2)

**Which to use?**
- **Manual:** When you want specific monster types
- **Wave:** When you want free monsters and evolution benefits

---

### Step 4: Monster Types Explained

Each monster type has different stats:

| Type | Cost | Speed | HP | Armor | Best For |
|------|------|------|----|----|----------|
| **Speed** | 30 DNA | ⚡⚡⚡⚡ | ⚡ | None | Quick rushes |
| **Tank** | 50 DNA | ⚡ | ⚡⚡⚡⚡ | High | Absorbing damage |
| **Swarm** | 20 DNA | ⚡⚡⚡ | ⚡ | None | Overwhelming numbers |
| **Stealth** | 40 DNA | ⚡⚡⚡ | ⚡⚡ | Medium | Harder to target |
| **Flying** | 35 DNA | ⚡⚡⚡⚡ | ⚡⚡ | None | Alternative paths |

**Strategy Tip:** Mix different types for best results!

---

### Step 5: Combat System

**What Happens:**
1. Your monsters spawn at green square
2. They automatically follow the gray path
3. Red towers detect monsters in range
4. Towers shoot **yellow projectiles** at monsters
5. Projectiles deal damage when they hit
6. Monsters have **health bars** above them:
   - 🟢 Green = High health (>50%)
   - 🟡 Yellow = Medium health (25-50%)
   - 🔴 Red = Low health (<25%)

**When Monsters Die:**
- HP reaches 0 → Monster dies
- Removed from game
- No reward

**When Monsters Succeed:**
- Reach blue goal → **SUCCESS!**
- You earn **+20 DNA**
- Goal infection increases (+10%)
- Monster's genes are saved for evolution

---

### Step 6: Evolution System 🧬

**This is the CORE feature that makes this game unique!**

#### How Evolution Works:

1. **Gene System:**
   - Each monster has "genes" (DNA code):
     - HP (health points)
     - Speed (movement speed)
     - Armor (damage reduction)
     - Size (visual size)
     - Color (appearance)
     - Ability (special powers)

2. **Success Tracking:**
   - Monsters that reach the goal = successful
   - Their genes are recorded
   - Fitness score calculated (distance traveled + health remaining)

3. **Evolution Process (After Each Wave):**
   ```
   Wave Completes
   ↓
   Successful monsters selected
   ↓
   Elite Selection (best 4 kept)
   ↓
   Crossover (combine genes from 2 parents)
   ↓
   Mutation (15% chance of random changes)
   ↓
   New Generation Created!
   ↓
   Next wave uses evolved monsters
   ```

4. **Result:**
   - Monsters get stronger over time
   - Better genes survive
   - Population adapts to challenges
   - Each generation improves!

**View Evolution:**
- Press **G** to open Gene Lab
- See current generation number
- View population statistics
- Check best performing monster

---

### Step 7: Resources & Economy

**DNA (Your Currency):**
- **Start with:** 100 DNA
- **Earn:** +20 per monster reaching goal
- **Earn:** +50 per completed wave
- **Spend:** Deploy monsters manually (20-50 DNA each)

**Goal Infection:**
- Increases when monsters reach goal
- Tracks your progress
- Shows in HUD (top-left)

**HUD Display (Top-Left):**
- **DNA:** Current currency (green)
- **Wave:** Current wave number
- **Generation:** Evolution generation (purple)
- **Monsters:** Currently alive (red)
- **Infection:** Goal infection % (blue)

---

### Step 8: Game Flow

**Complete Game Cycle:**

```
1. START GAME
   ↓
2. DEPLOY MONSTERS
   (Manual click OR press SPACE for wave)
   ↓
3. MONSTERS MOVE
   (Automatically along path)
   ↓
4. TOWERS ATTACK
   (Shoot at monsters)
   ↓
5. MONSTERS REACH GOAL
   (Earn DNA, genes saved)
   ↓
6. WAVE COMPLETES
   (All monsters dead or reached goal)
   ↓
7. EVOLUTION HAPPENS
   (New generation created)
   ↓
8. NEXT WAVE STARTS
   (With stronger monsters!)
   ↓
   REPEAT
```

---

### Step 9: Controls Reference

| Key | Action |
|-----|--------|
| **SPACE** | Start wave / Start game |
| **T** | Open tutorial |
| **G** | Open Gene Lab |
| **ESC** | Pause / Unpause |
| **Mouse** | Click monster buttons to deploy |

---

### Step 10: Strategy Tips

#### Early Game:
1. Deploy cheap **Swarm** monsters to build DNA
2. Let waves run to start evolution
3. Focus on getting monsters to goal (not killing towers)

#### Mid Game:
1. Mix monster types
2. Use **Speed** for quick rushes
3. Use **Tank** to absorb tower damage
4. Check Gene Lab (G) to see evolution progress

#### Late Game:
1. Evolved monsters should be stronger
2. Waves automatically use evolved monsters
3. Balance manual deployment with waves
4. Watch your monsters adapt and improve!

#### General Tips:
- **Don't try to destroy towers** - just get monsters to goal
- **Evolution is automatic** - let it work
- **DNA management** - save some for manual deployment
- **Mix strategies** - waves + manual deployment
- **Check Gene Lab** - see how monsters evolve

---

## 🎯 Common Mistakes to Avoid

❌ **Mistake 1:** Thinking you need to stop monsters
- ✅ **Correct:** You WANT monsters to reach the goal!

❌ **Mistake 2:** Trying to destroy towers
- ✅ **Correct:** Towers are obstacles, not targets

❌ **Mistake 3:** Only using one monster type
- ✅ **Correct:** Mix types for best results

❌ **Mistake 4:** Ignoring evolution
- ✅ **Correct:** Check Gene Lab, evolution makes monsters stronger

❌ **Mistake 5:** Spending all DNA immediately
- ✅ **Correct:** Save some DNA for strategic deployments

---

## 📊 Understanding the HUD

**Top-Left Panel:**
```
DNA: 100          ← Your currency
Wave: 0           ← Current wave
Generation: 0     ← Evolution generation
Monsters: 0       ← Currently alive
Infection: 0%     ← Goal infection
```

**Right Panel:**
```
Deploy Monsters
[Speed]   30 DNA
[Tank]    50 DNA
[Swarm]   20 DNA
[Stealth] 40 DNA
[Flying]  35 DNA
```

**Bottom-Left:**
```
SPACE - Start Wave
G - Gene Lab
ESC - Pause
```

---

## 🧬 Evolution Deep Dive

### What Gets Evolved?

**Genes that can evolve:**
- **HP:** 50-300 range
- **Speed:** 0.5-6.0 range
- **Armor:** 0-10 range
- **Size:** 10-40 range
- **Ability:** dash, shield, cloak, multiply

### Evolution Process:

1. **Selection:** Best performing monsters selected
2. **Crossover:** Two parents combine genes
3. **Mutation:** Random changes (15% chance)
4. **Elite:** Best 4 monsters always survive

### Why Evolution Matters:

- Monsters adapt to challenges
- Stronger monsters survive better
- Each generation improves
- Eventually monsters become very strong!

---

## 🎮 Quick Start Guide

**First Time Playing:**

1. **Start Game:** Run `python main.py`
2. **Tutorial:** Press **T** on menu (or SPACE to skip)
3. **Deploy:** Click a monster button OR press SPACE
4. **Watch:** Monsters move automatically
5. **Success:** Monsters reaching goal = DNA earned
6. **Evolution:** After wave, monsters evolve
7. **Repeat:** Keep playing, monsters get stronger!

---

## ❓ FAQ

**Q: Do I need to control monsters?**
A: No! Monsters move automatically along the path.

**Q: How do I win?**
A: Get monsters to reach the blue goal point. More monsters = more DNA = stronger evolution.

**Q: Can I destroy towers?**
A: No, towers are obstacles. Focus on getting monsters past them.

**Q: What's the point of evolution?**
A: Monsters get stronger over time, making it easier to reach the goal.

**Q: Should I use waves or manual deployment?**
A: Both! Waves are free and use evolved monsters. Manual gives you control.

**Q: How do I see evolution progress?**
A: Press **G** to open Gene Lab and see stats.

---

## 🎯 Your Goal

**Remember:** This is REVERSE tower defense!

- ✅ Get monsters to the goal
- ✅ Earn DNA
- ✅ Let evolution make monsters stronger
- ✅ Have fun watching your army evolve!

**Good luck! 🧬🎮**

