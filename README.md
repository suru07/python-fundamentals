# Python fundamentals for electronics

A small practice workbook for turning repeated timing measurements into a reproducible calculation. The data below are **synthetic**. This AI-assisted starter is provided for practice and carries no claim of completed student work.

## Learning objectives

Read a CSV file, distinguish units from values, and use a mean to describe a small group of repeated observations. Python 3 and its standard library are sufficient.

## First experiment

Run `python timing.py` from this directory. The script reads the bundled sample and reports the mean delay for each setting. For setting A, predict the result by averaging 98, 100 and 102 milliseconds before running the script.

| Task | Question to answer in your own notes |
| --- | --- |
| Change one value in a copy of the CSV | How much does the mean move? |
| Add a fourth trial | Does the number of observations still match the output? |
| Compare settings A and B | Does the larger mean imply larger variation? Use the range to explain. |
| Extend the program | Report the range alongside each mean and check it by hand. |

Use `python timing.py path/to/copy.csv` to try another dataset with the same columns. Keep measured data in a separate file and record the instrument, units and collection method before comparing it with synthetic examples.
