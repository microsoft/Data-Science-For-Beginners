# ਡਾਟਾ ਨਾਲ ਕੰਮ ਕਰਨਾ

![ਡਾਟਾ ਨਾਲ ਪਿਆਰ](../../../translated_images/pa/data-love.a22ef29e6742c852.webp)
> ਤਸਵੀਰ <a href="https://unsplash.com/@swimstaralex?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Alexander Sinn</a> ਵੱਲੋਂ <a href="https://unsplash.com/s/photos/data?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash 'ਤੇ</a>
  
ਇਨ੍ਹਾਂ ਪਾਠਾਂ ਵਿੱਚ, ਤੁਸੀਂ ਡਾਟਾ ਨੂੰ ਐਪਲੀਕੇਸ਼ਨਾਂ ਵਿੱਚ ਸੰਭਾਲਣ, ਬਦਲਣ ਅਤੇ ਵਰਤਣ ਦੇ ਕੁਝ ਤਰੀਕੇ ਸਿੱਖੋਗੇ। ਤੁਸੀਂ ਰਿਲੇਸ਼ਨਲ ਅਤੇ ਗੈਰ-ਰਿਲੇਸ਼ਨਲ ਡਾਟਾਬੇਸਾਂ ਬਾਰੇ ਅਤੇ ਇਹ ਵੀ ਸਿੱਖੋਗੇ ਕਿ ਡਾਟਾ ਉਨ੍ਹਾਂ ਵਿੱਚ ਕਿਵੇਂ ਸਟੋਰ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। ਤੁਸੀਂ ਡਾਟਾ ਸੰਭਾਲਣ ਲਈ Python ਨਾਲ ਕੰਮ ਕਰਨ ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ ਸਿੱਖੋਗੇ, ਅਤੇ Python ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਡਾਟਾ ਸੰਭਾਲਣ ਅਤੇ ਖੰਗਾਲਣ ਦੇ ਕਈ ਤਰੀਕੇ ਜਾਣੋਗੇ। 

## ਵਿਸ਼ੇ

1. [ਰਿਲੇਸ਼ਨਲ ਡਾਟਾਬੇਸ](05-relational-databases/README.md)
2. [ਗੈਰ-ਰਿਲੇਸ਼ਨਲ ਡਾਟਾਬੇਸ](06-non-relational/README.md)
3. [Python ਨਾਲ ਕੰਮ ਕਰਨਾ](07-python/README.md)
4. [ਡਾਟਾ ਤਿਆਰ ਕਰਨਾ](08-data-preparation/README.md)

## ਸ਼੍ਰੇਯ

ਇਹ ਪਾਠ ❤️ ਨਾਲ ਲਿਖੇ ਗਏ ਹਨ [Christopher Harrison](https://twitter.com/geektrainer), [Dmitry Soshnikov](https://twitter.com/shwars) ਅਤੇ [Jasmine Greenaway](https://twitter.com/paladique)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->