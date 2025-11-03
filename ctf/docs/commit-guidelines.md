# 🧾 Git Commit Message Convention

## 🎯 Syfte
Att hålla commit-historiken konsekvent, lätt att läsa och enkel att söka i.  
Alla i gruppen ska följa samma struktur.

---

## 📐 Struktur
Varje commit-meddelande består av tre delar:

```
<type>(<scope>): <short summary>

<body>

<footer>
```

**Exempel:**
```
feat(auth): add login form validation

Added frontend validation for login form.
Also improved error messages for missing fields.

Closes #12
```

---

## 🧩 Delar i detalj

### 1. **type** — vad för slags ändring?
| Type | Betydelse |
|------|------------|
| `feat` | Ny funktion |
| `fix` | Bugfix |
| `docs` | Endast dokumentation |
| `style` | Kodstil (mellanrum, format, utan logikändring) |
| `refactor` | Omstrukturering utan ändrad funktionalitet |
| `test` | Lägger till eller ändrar tester |
| `chore` | Övrigt (build, beroenden, CI-filer osv.) |

### 2. **scope** *(frivillig men rekommenderad)*  
Kort område i projektet, t.ex. `auth`, `api`, `ui`, `database`.  
Exempel:
```
fix(api): handle null response from backend
```

### 3. **summary**  
Kort beskrivning (max 72 tecken), skriv i **presens** och **imperativ form**:
- ✅ “add login validation”  
- ❌ “added login validation”  
- ❌ “adds login validation”

### 4. **body (valfritt)**  
Förklara *varför* ändringen gjordes, inte bara *vad*.

Exempel:
```
feat(game): add new scoring logic

Implemented new algorithm for team scoring.
Improves fairness and supports tie-breakers.
```

### 5. **footer (valfritt)**  
För referenser, ärenden eller breaking changes.
Exempel:
```
Closes #23
BREAKING CHANGE: renamed `UserData` to `PlayerData`
```

---

## 📘 Exempel

| Typ | Commit |
|-----|--------|
| Ny funktion | `feat(ui): add dark mode toggle` |
| Bugfix | `fix(auth): handle invalid token correctly` |
| Refaktorering | `refactor(database): simplify query builder` |
| Dokumentation | `docs(readme): update setup instructions` |
| Test | `test(game): add unit tests for score calculation` |

---

## 🧠 Tips
- Håll commits små och fokuserade på **en logisk ändring**.  
- Kör `git commit --verbose` för att skriva längre meddelanden.  
- Om ni vill, kan ni använda **commitlint** och **husky** för att automatiskt validera formatet.
