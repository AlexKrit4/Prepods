# 📤 Как загрузить в Stake Engine

## 1. Сборка Frontend

```bash
cd d:\stake_slot\slot-pixi
npm run build
```

Готовые файлы появятся в `dist/`

---

## 2. Генерация Math файлов

```bash
cd d:\stake_slot\our-slot-math
python stake_exporter.py
```

Файлы появятся в `output/stake_export/`:

- `index.json`
- `lookUpTable_base.csv`
- `books_base.jsonl.zst`

---

## 3. Загрузка в Stake Engine

### Frontend:

1. Зайти на https://engine.stake.com/
2. Открыть свою игру → **Files**
3. Нажать **Import** → выбрать папку `slot-pixi/dist/`
4. Нажать **Publish Game** → **Front End**

### Math:

1. Открыть свою игру → **Math**
2. Нажать **Import** → выбрать папку `our-slot-math/output/stake_export/`
3. Нажать **Publish Game** → **Math**

---

## 4. Тестирование

1. Открыть **Developer**
2. Нажать **Start game session**
3. Нажать **Launch in New Tab**

Готово! 🎰
