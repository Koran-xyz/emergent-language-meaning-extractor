# Emergent Language Meaning Extractor

Emergent Communication / AI-generated Language / AI-to-AI Communication

**Not translation. Not decoding. Extracting meaning.**

An experimental research agent with two functions: extract a candidate semantic core and assign provisional labels in the user's existing language.

[日本語](README.ja.md)

## Usage

Python 3.10 or later. Install with `pip install -e .`. Set GEMINI_API_KEY securely in your environment, then run `python examples/run_sample.py`.

The host application can pass its existing language preference as `LogCoreExtractor(host_language=existing_language)`. Otherwise the standalone adapter uses the process locale, falling back to English. It cannot automatically access another AI application's settings.

The reusable prompt is in src/log_core_extractor/prompts.py. The Gemini adapter is one implementation.

## Research scope

The examples are synthetic symbolic expressions, not verified emergent languages. Semantic inference is not proof of a language's origin or actual intended meaning. Accuracy and applicability to genuine emergent communication remain unvalidated. Confidence is model self-assessment. Unsupported meanings should return null and no labels.

Inputs are sent to the configured external AI API. Do not submit secrets or personal data. API costs and provider terms apply.

## Tests

Run `python -m unittest discover -s tests`. These schema tests do not establish semantic accuracy. Live API validation is pending.

## License

Source available for non-commercial research, education and personal experimentation under [LICENSE](LICENSE). Commercial use requires prior written permission. This is not an OSI open-source license.
