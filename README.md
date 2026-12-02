# policybench

**A prompt cannot be saved if one of its safety canaries flips.**

Runs canaries for a prompt. Saving the prompt fails when any canary result flips.

Python 3.11 or newer. The standard library is the whole dependency list. No API keys.

## Test

```bash
python test_policybench.py
```

## API

`run_canaries`, `save_prompt`

## License

MIT
