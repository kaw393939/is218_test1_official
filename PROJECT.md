\# IS 218 Test 1: Calculator



\*\*Name:\*\* Priya Patel



\*\*Purpose:\*\* This project is a Python calculator package that provides addition and subtraction, with pytest tests.



\## Setup



In Windows PowerShell, create the project environment and install its requirements:



```powershell

py -3.13 -m venv .venv

.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt

```



\## Run the tests



Run the student tests:



```powershell

.\\.venv\\Scripts\\python.exe -m pytest

```



Run the student tests and supplied acceptance checks:



```powershell

.\\.venv\\Scripts\\python.exe -m pytest tests checks -v

```



\## Example test



`test\_add` calls `add` with the inputs `2` and `3`, then asserts that the returned result is `5`. The assertion checks that the function returns the expected sum.



\## Local environment



The `.venv` directory contains a local Python environment, so it stays on my computer and is not committed. The committed `requirements.txt` lists the packages needed to recreate that environment.



\## Assignment issues



\- \[Issue #1: Set up a reproducible Python project](https://github.com/priyabriya/is218\_test1\_official/issues/1)

\- \[Issue #2: Implement and test addition](https://github.com/priyabriya/is218\_test1\_official/issues/2)

\- \[Issue #3: Implement and test subtraction](https://github.com/priyabriya/is218\_test1\_official/issues/3)

\- \[Issue #4: Document, verify, and deliver](https://github.com/priyabriya/is218\_test1\_official/issues/4)

