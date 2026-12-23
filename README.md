# factory-trial

A scratch repository for live runs of [factory-core](https://github.com/PuddleHQ/factory-core).
Its pull requests are written, reviewed and merged by the factory. Nothing here is meant for use.

`wordkit` is a small Python package of text functions with no dependencies.
`count_sentences(text)` returns the number of sentences in a text.
`average_sentence_length(text)` returns the number of words per sentence, or `0.0` without sentences.

Run the tests with `python3 -m unittest discover -s tests`.
