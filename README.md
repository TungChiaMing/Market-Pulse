# Market Pulse

## Environment Setup

```bash
poetry install
poetry lock
# vscode python select interpreter: pypoetry virtualenvs
poetry config --list | grep virtualenvs
poetry config virtualenvs.auto-activate true
```

```bash
poetry add ${your packages}
```
## Modify

```bash
heroku login
git add .
git commit -m "{your commit}"
git push heroku origin
```


## Create DB

### Push to heroku postgre database
```bash
heroku pg:psql -a market-pulse -c "\i schema.sql"
```

## Messaging API reference

https://developers.line.biz/en/reference/messaging-api/


## Issue

### Fix poetry.group.dev.dependencies

```bash
poetry remove --group dev black isort || true
poetry remove uvicorn uvloop httptools || true\n
rm -f poetry.lock
poetry lock
poetry add 'uvicorn[standard]^0.30'
poetry add --group dev 'black>=24.8.0' 'isort>=5.13.2'
poetry install
```