# ਹਵਾਈ ਅੱਡਿਆਂ ਦਾ ਡਾਟਾ ਦਿਖਾਉਣਾ

ਤੁਹਾਨੂੰ ਇੱਕ [ਡਾਟਾਬੇਸ](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) ਉੱਤੇ ਬਣਿਆ [SQLite](https://sqlite.org/index.html) ਦਿੱਤਾ ਗਿਆ ਹੈ, ਜਿਸ ਵਿੱਚ ਹਵਾਈ ਅੱਡਿਆਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਹੈ। ਸਕੀਮਾ ਹੇਠਾਂ ਦਿਖਾਈ ਗਈ ਹੈ। ਤੁਸੀਂ ਵਰਤੋਗੇ [SQLite ਐਕਸਟੈਂਸ਼ਨ](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) ਵਿੱਚ [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) ਵੱਖ-ਵੱਖ ਸ਼ਹਿਰਾਂ ਦੇ ਹਵਾਈ ਅੱਡਿਆਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦਿਖਾਉਣ ਲਈ।

## ਹਦਾਇਤਾਂ

ਅਸਾਈਨਮੈਂਟ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਤੁਹਾਨੂੰ ਕੁਝ ਕਦਮ ਚੁੱਕਣੇ ਪੈਣਗੇ। ਤੁਹਾਨੂੰ ਕੁਝ ਸੌਫਟਵੇਅਰ ਟੂਲ ਸਥਾਪਤ ਕਰਨੇ ਅਤੇ ਨਮੂਨਾ ਡਾਟਾਬੇਸ ਡਾਊਨਲੋਡ ਕਰਨਾ ਪਵੇਗਾ।

### ਆਪਣਾ ਸਿਸਟਮ ਸੈੱਟ ਅੱਪ ਕਰੋ

ਤੁਸੀਂ ਡਾਟਾਬੇਸ ਨਾਲ ਕੰਮ ਕਰਨ ਲਈ Visual Studio Code ਅਤੇ SQLite ਐਕਸਟੈਂਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹੋ।

1. ਇਸ ਵੈੱਬਸਾਈਟ 'ਤੇ ਜਾਓ [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) ਅਤੇ Visual Studio Code ਸਥਾਪਤ ਕਰਨ ਲਈ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
1. ਸਥਾਪਤ ਕਰੋ [SQLite ਐਕਸਟੈਂਸ਼ਨ](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Marketplace ਪੰਨੇ 'ਤੇ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਅਨੁਸਾਰ ਐਕਸਟੈਂਸ਼ਨ

### ਡਾਟਾਬੇਸ ਡਾਊਨਲੋਡ ਕਰਕੇ ਖੋਲ੍ਹੋ

ਅੱਗੇ, ਤੁਸੀਂ ਡਾਟਾਬੇਸ ਡਾਊਨਲੋਡ ਕਰਕੇ ਖੋਲ੍ਹੋਗੇ।

1. ਡਾਊਨਲੋਡ ਕਰੋ [GitHub ਤੋਂ ਡਾਟਾਬੇਸ ਫ਼ਾਈਲ](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) ਅਤੇ ਇਸਨੂੰ ਕਿਸੇ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਸੇਵ ਕਰੋ
1. Visual Studio Code ਖੋਲ੍ਹੋ
1. SQLite ਐਕਸਟੈਂਸ਼ਨ ਵਿੱਚ ਡਾਟਾਬੇਸ ਖੋਲ੍ਹਣ ਲਈ ਇਹ ਚੁਣੋ **Ctl-Shift-P** (ਜਾਂ **Cmd-Shift-P** Mac ਉੱਤੇ) ਅਤੇ ਟਾਈਪ ਕਰੋ `SQLite: Open database`
1. ਚੁਣੋ **ਫ਼ਾਈਲ ਵਿੱਚੋਂ ਡਾਟਾਬੇਸ ਚੁਣੋ** ਅਤੇ ਖੋਲ੍ਹੋ **airports.db** ਉਹ ਫ਼ਾਈਲ ਜੋ ਤੁਸੀਂ ਪਹਿਲਾਂ ਡਾਊਨਲੋਡ ਕੀਤੀ ਸੀ
1. ਡਾਟਾਬੇਸ ਖੋਲ੍ਹਣ ਤੋਂ ਬਾਅਦ (ਤੁਹਾਨੂੰ ਸਕ੍ਰੀਨ 'ਤੇ ਕੋਈ ਬਦਲਾਅ ਨਹੀਂ ਦਿੱਸੇਗਾ), ਨਵੀਂ ਕਵੇਰੀ ਵਿੰਡੋ ਬਣਾਉਣ ਲਈ ਇਹ ਚੁਣੋ **Ctl-Shift-P** (ਜਾਂ **Cmd-Shift-P** Mac ਉੱਤੇ) ਅਤੇ ਟਾਈਪ ਕਰੋ `SQLite: New query`

ਖੁੱਲ੍ਹਣ ਤੋਂ ਬਾਅਦ, ਨਵੀਂ ਕਵੇਰੀ ਵਿੰਡੋ ਦੀ ਵਰਤੋਂ ਡਾਟਾਬੇਸ ਉੱਤੇ SQL ਸਟੇਟਮੈਂਟਾਂ ਚਲਾਉਣ ਲਈ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ। ਤੁਸੀਂ ਕਮਾਂਡ ਵਰਤ ਸਕਦੇ ਹੋ **Ctl-Shift-Q** (ਜਾਂ **Cmd-Shift-Q** Mac ਉੱਤੇ) ਡਾਟਾਬੇਸ ਉੱਤੇ ਕਵੇਰੀਆਂ ਚਲਾਉਣ ਲਈ।

> [!NOTE] 
> SQLite ਐਕਸਟੈਂਸ਼ਨ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ, ਤੁਸੀਂ ਇਸਦੇ [ਦਸਤਾਵੇਜ਼](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## ਡਾਟਾਬੇਸ ਸਕੀਮਾ

ਡਾਟਾਬੇਸ ਦੀ ਸਕੀਮਾ ਉਸਦੇ ਟੇਬਲਾਂ ਦਾ ਡਿਜ਼ਾਈਨ ਅਤੇ ਬਣਤਰ ਹੁੰਦੀ ਹੈ। **airports** ਡਾਟਾਬੇਸ ਵਿੱਚ ਦੋ ਟੇਬਲ ਹਨ, `cities`ਜਿਸ ਵਿੱਚ ਯੂਨਾਈਟਿਡ ਕਿੰਗਡਮ ਅਤੇ ਆਇਰਲੈਂਡ ਦੇ ਸ਼ਹਿਰਾਂ ਦੀ ਸੂਚੀ ਹੈ, ਅਤੇ `airports`ਜਿਸ ਵਿੱਚ ਸਾਰੇ ਹਵਾਈ ਅੱਡਿਆਂ ਦੀ ਸੂਚੀ ਹੈ। ਕਿਉਂਕਿ ਕੁਝ ਸ਼ਹਿਰਾਂ ਵਿੱਚ ਕਈ ਹਵਾਈ ਅੱਡੇ ਹੋ ਸਕਦੇ ਹਨ, ਇਸ ਲਈ ਜਾਣਕਾਰੀ ਸੰਭਾਲਣ ਵਾਸਤੇ ਦੋ ਟੇਬਲ ਬਣਾਏ ਗਏ ਸਨ। ਇਸ ਅਭਿਆਸ ਵਿੱਚ ਤੁਸੀਂ ਵੱਖ-ਵੱਖ ਸ਼ਹਿਰਾਂ ਦੀ ਜਾਣਕਾਰੀ ਦਿਖਾਉਣ ਲਈ ਜੋੜਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋਗੇ।

| ਸ਼ਹਿਰ           |
| ---------------- |
| id (PK, integer) |
| ਸ਼ਹਿਰ (text)      |
| ਦੇਸ਼ (text)   |

| ਹਵਾਈ ਅੱਡੇ                         |
| -------------------------------- |
| id (PK, integer)                 |
| ਨਾਮ (text)                      |
| ਕੋਡ (text)                      |
| city_id (ਵਿੱਚ id ਲਈ FK **ਸ਼ਹਿਰ**) |

## ਅਸਾਈਨਮੈਂਟ

ਹੇਠ ਲਿਖੀ ਜਾਣਕਾਰੀ ਵਾਪਸ ਕਰਨ ਲਈ ਕਵੇਰੀਆਂ ਬਣਾਓ:

1. ਸਾਰੇ ਸ਼ਹਿਰਾਂ ਦੇ ਨਾਮ `Cities` ਟੇਬਲ ਵਿੱਚ
1. ਆਇਰਲੈਂਡ ਦੇ ਸਾਰੇ ਸ਼ਹਿਰ `Cities` ਟੇਬਲ ਵਿੱਚ
1. ਸਾਰੇ ਹਵਾਈ ਅੱਡਿਆਂ ਦੇ ਨਾਮ, ਉਨ੍ਹਾਂ ਦੇ ਸ਼ਹਿਰ ਅਤੇ ਦੇਸ਼ ਸਮੇਤ
1. ਯੂਨਾਈਟਿਡ ਕਿੰਗਡਮ ਦੇ ਲੰਡਨ ਵਿੱਚ ਸਾਰੇ ਹਵਾਈ ਅੱਡੇ

## ਮੁਲਾਂਕਣ ਮਾਪਦੰਡ

| ਸ਼ਾਨਦਾਰ | ਤਸੱਲੀਬਖ਼ਸ਼ | ਸੁਧਾਰ ਦੀ ਲੋੜ ਹੈ |
| --------- | -------- | ----------------- |
| ਚਲਾਈਆਂ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਚਾਰ ਸਿਰਫ਼-ਪੜ੍ਹਨ ਵਾਲੀਆਂ ਕਵੇਰੀਆਂ ਮੰਗੇ ਗਏ ਕਾਲਮ ਅਤੇ ਸਹੀ ਕਤਾਰਾਂ ਵਾਪਸ ਕਰਦੀਆਂ ਹਨ; ਬਿਨਾਂ ਮੇਲ ਵਾਲੇ ਹਵਾਈ ਅੱਡਿਆਂ ਦੀ ਵਿਆਖਿਆ ਕਰਦੀਆਂ ਹਨ | ਘੱਟੋ-ਘੱਟ ਤਿੰਨ ਕਵੇਰੀਆਂ ਕੰਮ ਕਰਦੀਆਂ ਹਨ, ਪਰ ਜੋੜਾਂ ਜਾਂ ਵਿਆਖਿਆ ਨੂੰ ਸਪਸ਼ਟ ਕਰਨ ਦੀ ਲੋੜ ਹੈ | ਤਿੰਨ ਤੋਂ ਘੱਟ ਸਹੀ ਕਵੇਰੀਆਂ, ਜਾਂ ਮੇਲ ਖਾਂਦੀ ਕੁੰਜੀ ਤੋਂ ਬਿਨਾਂ ਜੋੜ |

## ਹਵਾਲਾ ਕਵੇਰੀਆਂ ਅਤੇ ਜਾਂਚਾਂ

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਸ਼ਾਮਲ ਹੈ `airports.db`; ਕਲੋਨ ਕਰਨ ਤੋਂ ਬਾਅਦ ਡਾਊਨਲੋਡ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ। SQLite-ਸਮਰੱਥ ਐਡੀਟਰ ਜਾਂ Python ਦੀ ਮਿਆਰੀ ਲਾਇਬ੍ਰੇਰੀ `sqlite3` ਇਸਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਕਵੇਰੀ ਕਰ ਸਕਦੀ ਹੈ। ਗਿਣਤੀਆਂ ਮੇਲਾਉਣ ਲਈ ਡਾਟਾਬੇਸ ਵਿੱਚ ਸੋਧ ਨਾ ਕਰੋ।

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

ਬੰਡਲ ਕੀਤੇ ਸੰਸਕਰਣ ਲਈ, ਇਹ ਗਿਣਤੀਆਂ ਉਮੀਦ ਕਰੋ: **170**, **16**, **180** ਅਤੇ **6** ਕਤਾਰਾਂ ਹਨ। ਇੱਥੇ 181 ਹਵਾਈ ਅੱਡੇ ਹਨ, ਪਰ ਇੱਕ ਦਾ ਕੋਈ ਮੇਲ ਖਾਂਦਾ ਸ਼ਹਿਰ ਨਹੀਂ ਹੈ; ਅੰਦਰੂਨੀ ਜੋੜ ਉਸਨੂੰ ਬਾਹਰ ਰੱਖਦਾ ਹੈ। ਉਸਨੂੰ ਲੱਭਣ ਲਈ ਵਰਤੋ `LEFT JOIN` ਅਤੇ `WHERE cities.id IS NULL`। ਜਦੋਂ ਕੁੰਜੀਆਂ ਵਿਲੱਖਣ ਨਾ ਹੋਣ ਤਾਂ ਜੋੜ ਨਾਲ ਕਤਾਰਾਂ ਦੀ ਗਿਣਤੀ ਵੀ ਵਧ ਸਕਦੀ ਹੈ, ਇਸ ਲਈ ਟੇਬਲਾਂ ਦੇ ਆਕਾਰ ਬਰਾਬਰ ਮੰਨਣ ਦੀ ਬਜਾਏ ਹਮੇਸ਼ਾ ਕੁੰਜੀਆਂ ਦੀ ਜਾਂਚ ਕਰੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->