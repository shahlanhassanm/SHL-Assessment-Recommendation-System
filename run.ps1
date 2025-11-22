# SHL Project Helper Script

param(
    [string]$command = 'help'
)

function Show-Help {
    Write-Host '
Available commands:
    setup     - Create virtual environment and install dependencies
    activate  - Activate virtual environment
    scrape    - Run web scraper
    train     - Train recommendation model
    api       - Start Flask API
    eval      - Evaluate model
    test      - Run tests
    clean     - Clean temporary files
    help      - Show this help
    ' -ForegroundColor Cyan
}

switch ($command) {
    'setup' {
        Write-Host 'Setting up project...' -ForegroundColor Green
        python -m venv venv
        .\venv\Scripts\Activate.ps1
        pip install -r requirements.txt
    }
    'activate' {
        .\venv\Scripts\Activate.ps1
    }
    'scrape' {
        python scraper.py
    }
    'train' {
        python recommendation_engine.py
    }
    'api' {
        python app.py
    }
    'eval' {
        python evaluate.py
    }
    'clean' {
        Remove-Item -Recurse -Force models\chroma_db -ErrorAction SilentlyContinue
        Remove-Item __pycache__ -Recurse -Force -ErrorAction SilentlyContinue
        Write-Host 'Cleaned temporary files' -ForegroundColor Green
    }
    default {
        Show-Help
    }
}
