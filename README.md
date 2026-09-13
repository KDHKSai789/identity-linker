# Identity Linker

Identity Linker is an identity-correlation and OSINT analysis tool that discovers potential online identities from a keyword or username, correlates information across multiple sources, represents discovered relationships as a graph, and assigns confidence scores using a hybrid machine-learning approach.

The project combines public-source discovery, web crawling, username prediction, Sherlock-based profile scanning, email correlation, Neo4j graph analysis, and machine-learning-based confidence scoring in a single workflow.

## Features

- Multi-source username discovery
- GitHub user discovery
- GitLab user discovery
- Reddit user discovery
- Search-engine-based crawling
- Username variation prediction
- Sherlock-based profile discovery
- Candidate email generation
- Gravatar-based email verification
- Gravatar-based username discovery
- Neo4j identity relationship graph
- Graph-based feature extraction
- Hybrid ML confidence scoring
- Fuzzy username similarity matching
- Concurrent identity scanning
- Live Streamlit dashboard
- Interactive graph visualization

## How It Works

Identity Linker follows a multi-stage discovery and correlation pipeline.

    Keyword / Username
            |
            v
    API-Based Discovery
      /      |       \
 GitHub   GitLab   Reddit
      \      |       /
            v
      Web Crawling
            |
            v
    Username Prediction
            |
            v
     Candidate Identities
            |
            +-------------------+
            |                   |
            v                   v
     Email Generation     Sherlock Scanner
            |                   |
            v                   v
     Email Verification   Platform Profiles
            |
            v
     Email OSINT / Gravatar
            |
            +---------+---------+
                      |
                      v
              Neo4j Identity Graph
                      |
                      v
              Graph Feature Extraction
                      |
                      v
              Hybrid ML Scoring
                      |
                      v
              Confidence Score
                      |
                      v
              Streamlit Dashboard
                      |
                      v
             Results + Graph View

## Discovery Pipeline

### 1. API Discovery

The system queries multiple public APIs to discover candidate usernames.

Currently supported sources include:

- GitHub
- GitLab
- Reddit

The discovered usernames are combined into a single candidate set.

### 2. Web Crawling

The crawler performs a search-engine-based discovery step and extracts potential usernames from discovered GitHub and Reddit URLs.

### 3. Username Prediction

The system generates common username variations from discovered usernames.

Examples include variations such as:

    username
    username123
    real_username
    username_dev
    username01
    username.email-style variation

These candidates can then be checked against external profile sources.

### 4. Sherlock Scanning

The project integrates with Sherlock to search for the candidate username across supported online platforms.

The scanner collects discovered profile information including:

- Platform
- Profile URL

The Sherlock executable path is configured in `config.py`.

### 5. Email Candidate Generation

For discovered usernames, the system generates candidate email addresses using supported domains such as:

- Gmail
- ProtonMail
- Outlook
- Yahoo

These are treated as candidates for subsequent verification.

### 6. Email Verification

Candidate emails are checked using Gravatar availability.

The system calculates an MD5 hash of the normalized email address and checks whether a corresponding Gravatar profile exists.

### 7. Email OSINT

When a candidate email is associated with a Gravatar profile, the system attempts to retrieve the profile's preferred username.

This can provide an additional identity signal for correlation.

## Identity Graph

Identity relationships are stored in Neo4j.

The graph models relationships between:

    Person
       |
       | HAS_USERNAME
       v
    Username
       |
       | FOUND_ON
       v
    Account

    Username
       |
       | HAS_EMAIL
       v
    Email

The graph allows discovered identity information to be represented as connected entities rather than isolated search results.

## Graph Features

The project extracts graph-based signals for discovered usernames.

Current features include:

- Number of discovered platform accounts
- Number of associated email records

These values are used as additional signals by the confidence-scoring model.

## Hybrid Machine Learning

Identity Linker combines fuzzy string similarity with verification and graph-derived features.

The confidence model uses:

- Username similarity
- Email verification status
- Platform count
- Email count

Username similarity is calculated using RapidFuzz.

The resulting feature vector is passed to a Logistic Regression model.

The model returns a probability that is converted into a percentage confidence score.

### Example Feature Vector

    [
        username_similarity,
        email_verified,
        platform_count,
        email_count
    ]

The resulting score is used to indicate how strongly the discovered account is associated with the input identity.

## Concurrent Scanning

Identity Linker uses a `ThreadPoolExecutor` to process discovered usernames concurrently.

The current implementation uses up to 10 worker threads for identity scanning.

This allows multiple candidate usernames to be processed without waiting for every previous scan to finish.

## Streamlit Dashboard

The project provides an interactive Streamlit dashboard.

The dashboard allows the user to:

1. Enter a username or keyword.
2. Start an identity scan.
3. View discovered accounts as results arrive.
4. Monitor scan progress.
5. View the generated identity graph.
6. Inspect the final scan results.

The dashboard is implemented in:

    dashboard.py

## Technologies Used

### Programming Language

- Python

### Web Interface

- Streamlit

### Data Collection

- Requests
- BeautifulSoup

### OSINT / Profile Discovery

- Sherlock

### Graph Database

- Neo4j

### Machine Learning

- Scikit-learn
- Logistic Regression
- NumPy

### Similarity Analysis

- RapidFuzz

### Data Visualization

- PyVis
- Vis Network

### Frontend Assets

- HTML
- JavaScript
- CSS

## Project Structure

    identity-linker/
    |
    ├── main.py
    ├── dashboard.py
    ├── config.py
    |
    ├── api_discovery.py
    ├── crawler.py
    ├── predictor.py
    ├── sherlock_scanner.py
    |
    ├── email_generator.py
    ├── email_verifier.py
    ├── email_osint.py
    |
    ├── graph_db.py
    ├── graph_features.py
    ├── graph_visualizer.py
    |
    ├── hybrid_ml.py
    ├── background_crawler.py
    |
    ├── requirements.txt
    ├── lib/
    │   ├── bindings/
    │   ├── tom-select/
    │   └── vis-9.1.2/
    |
    └── venv/

## Main Components

### main.py

Coordinates the complete identity-linking workflow.

It:

- Discovers candidate usernames
- Runs crawling and username prediction
- Generates candidate emails
- Performs email verification
- Performs email OSINT
- Runs Sherlock scans
- Extracts graph features
- Calculates confidence scores
- Stores relationships in Neo4j
- Processes candidates concurrently

### api_discovery.py

Provides API-based username discovery from:

- GitHub
- GitLab
- Reddit

### crawler.py

Uses web search results to identify potential usernames from public GitHub and Reddit URLs.

### predictor.py

Generates candidate username variations from an input username.

### sherlock_scanner.py

Runs the Sherlock command-line scanner and extracts discovered platform profiles.

### email_generator.py

Generates candidate email addresses from usernames using a predefined list of email domains.

### email_verifier.py

Checks candidate email addresses through Gravatar availability.

### email_osint.py

Attempts to retrieve additional username information from Gravatar profiles.

### graph_db.py

Provides the Neo4j graph interface and creates relationships between:

- Persons
- Usernames
- Accounts
- Emails

### graph_features.py

Extracts graph-derived features for the machine-learning pipeline.

### hybrid_ml.py

Implements the confidence-scoring model using:

- RapidFuzz similarity
- Logistic Regression
- NumPy feature vectors

### graph_visualizer.py

Generates the interactive graph representation using Neo4j and PyVis.

### dashboard.py

Provides the Streamlit user interface and displays:

- Scan results
- Progress
- Interactive identity graph

### background_crawler.py

Provides a background execution mechanism for periodically processing registered keywords.

## Requirements

Before running Identity Linker, install:

- Python 3
- pip
- Neo4j
- Sherlock
- Git

The project also requires an internet connection because several discovery and verification components access public web services.

## Installation

### 1. Clone the Repository

    git clone https://github.com/KDHKSai789/identity-linker.git

### 2. Enter the Project Directory

    cd identity-linker

### 3. Create a Virtual Environment

Linux/macOS:

    python3 -m venv venv

Windows:

    python -m venv venv

### 4. Activate the Virtual Environment

Linux/macOS:

    source venv/bin/activate

Windows:

    venv\Scripts\activate

### 5. Install Python Dependencies

    pip install -r requirements.txt

## Neo4j Setup

Identity Linker uses Neo4j to store identity relationships and graph features.

Start a local Neo4j instance and make sure the Bolt interface is available.

The default configuration expects:

    URI: bolt://localhost:7687
    Username: neo4j

Update the credentials in:

    config.py

Example:

    NEO4J_URI="bolt://localhost:7687"
    NEO4J_USER="neo4j"
    NEO4J_PASSWORD="your_password"

Do not commit real passwords or credentials to a public repository.

## Sherlock Setup

Identity Linker uses Sherlock for username-based profile discovery.

Install Sherlock separately and make sure the executable is available.

The current project configuration uses:

    SHERLOCK_PATH="/home/dindi/.local/bin/sherlock"

If Sherlock is installed somewhere else, update `SHERLOCK_PATH` in:

    config.py

For portability, configure this path according to the local machine.

## Running the Dashboard

After completing the dependencies and external service setup, run:

    streamlit run dashboard.py

Streamlit will display a local URL such as:

    http://localhost:8501

Open the URL in a browser.

## Using Identity Linker

### Step 1: Start Neo4j

Make sure the Neo4j database is running.

### Step 2: Start the Dashboard

    streamlit run dashboard.py

### Step 3: Enter a Username or Keyword

Enter the identity keyword you want to investigate.

### Step 4: Start the Scan

Click:

    Scan

### Step 5: Monitor Results

The dashboard displays discovered accounts as they are processed.

Results include information such as:

- Username
- Platform
- Profile URL
- Confidence score

### Step 6: Inspect the Identity Graph

After scanning is complete, the application generates an interactive graph showing relationships between discovered identity entities.

## Confidence Score

The confidence score is not a statement of real-world identity certainty.

It is a model-generated score based on the signals currently implemented by the project.

The current scoring model considers:

- Similarity between the input keyword and discovered username
- Whether an email candidate was verified
- Number of associated platform accounts
- Number of associated email records

Higher scores indicate stronger agreement between these implemented signals.

## Privacy and Responsible Use

Identity Linker is intended for authorized security research, OSINT experimentation, digital investigations, and educational purposes.

The tool works with information obtained from public services and should only be used where the user has a legitimate reason to perform the investigation.

Do not use the project to:

- Harass or stalk individuals
- Obtain unauthorized private information
- Circumvent access controls
- Conduct unauthorized surveillance
- Violate platform terms of service
- Target individuals without a legitimate purpose

Always respect applicable laws, service policies, and privacy requirements.

## Limitations

- Results depend on the availability and behavior of external services.
- Search-engine results can change over time.
- Sherlock coverage depends on the platforms supported by the installed Sherlock version.
- Email verification currently relies on Gravatar availability.
- The ML model currently uses a small predefined training dataset.
- Graph features currently focus on platform and email counts.
- Neo4j must be available for graph operations.
- Sherlock must be separately installed and configured.
- External API rate limits may affect discovery.
- The project does not prove that multiple online accounts belong to the same real-world person.

## Future Improvements

- More public-source discovery providers
- Improved entity-resolution algorithms
- Larger and better-curated ML training datasets
- Additional graph-based features
- Temporal identity analysis
- More advanced confidence calibration
- Configurable discovery sources
- Improved error handling
- API rate-limit handling
- Secure configuration through environment variables
- Containerized deployment
- Better dashboard analytics
- Exportable investigation reports
- Role-based access control
- Audit logging

## Architecture Summary

Identity Linker combines multiple technologies into a single identity-analysis workflow:

    Public APIs
        +
    Web Crawling
        +
    Username Prediction
        +
    Sherlock
        +
    Email Signals
        +
    Neo4j Graph
        +
    Machine Learning
        +
    Streamlit
        =
    Identity Correlation Platform

## Project Purpose

The project explores how information from multiple public sources can be combined into a structured identity graph.

Instead of treating each discovered profile as an independent result, Identity Linker attempts to correlate usernames, platforms, accounts, and email-related signals and represent their relationships in a graph.

The project also demonstrates how machine-learning-based confidence scoring can be combined with graph-derived signals to prioritize discovered identities.

## License

This project is intended for educational, security research, and authorized OSINT purposes.
