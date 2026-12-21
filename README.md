# Dinosaur Quiz

**Course:** 420-G40-HR – Advanced Topics in Computer Science I  
**Project:** Dinosaur Trivia Quiz  
**Language:** Python  
**Web Framework:** Bottle  

## Description

This project is a small trivia website based on real dinosaur facts from the Natural History Museum's Dino Directory.

The program collects dinosaur information using web scraping, saves the information in a JSON file, and uses it to generate a random quiz with five questions.

The website is built using Python and Bottle. Players can answer multiple-choice questions, submit their answers, view their final score, and start another quiz.

This project demonstrates web scraping, HTML parsing, JSON data storage, random question generation, web application development, and automated testing.

## Data Source

The dinosaur facts are collected from the Natural History Museum's Dino Directory:

https://www.nhm.ac.uk/discover/dino-directory/name/name-az-all/gallery.html

**Credit:** Natural History Museum – Dino Directory.

The scraper discovers dinosaur profile links from the gallery and collects available information from individual profiles.

## Features

- Discovers dinosaur profile links automatically from the Natural History Museum's Dino Directory.
- Collects information from 20 random dinosaur profiles.
- Extracts available dinosaur facts from individual profile pages.
- Handles missing or unavailable information.
- Saves collected dinosaur information in a local JSON file.
- Generates five random trivia questions for each quiz.
- Uses eight question templates to generate different types of trivia questions.
- Provides four multiple-choice answer options for each question.
- Checks submitted answers and calculates the final score.
- Displays quiz results to the player.
- Allows players to start another quiz.
- Includes automated unit tests for scraping, parsing, question generation, and quiz scoring.

## Technologies Used

- Python
- Bottle
- Web scraping
- HTML parsing
- JSON
- HTML and CSS
- Python unittest

## Project Structure

```text
dinosaur-quiz/
│
├── app.py
├── scraper.py
├── trivia.py
├── dinosaurs.json
├── test_quiz.py
├── sample_profile.html
├── README.md
├── .gitignore
│
└── views/
    └── quiz.tpl
```

### Project Files

| File | Description |
|---|---|
| `app.py` | Runs the Bottle web application and handles quiz submissions and scoring. |
| `scraper.py` | Downloads the dinosaur gallery, discovers profile links, and collects information from 20 random dinosaur profiles. |
| `trivia.py` | Loads dinosaur data and generates five random trivia questions using eight question templates. |
| `dinosaurs.json` | Stores the collected dinosaur information. |
| `test_quiz.py` | Contains unit tests for scraping, parsing, question generation, and quiz scoring. |
| `sample_profile.html` | Local example HTML used for testing profile parsing. |
| `views/quiz.tpl` | HTML template used to display the quiz and results. |
| `.gitignore` | Lists files and folders that Git should ignore. |

## Installation

Make sure Python 3 is installed on your computer.

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/python-dinosaur-quiz.git
```

Navigate to the project folder:

```bash
cd python-dinosaur-quiz
```

Install the required Python package:

```bash
pip install bottle
```

## Running the Scraper

Run the scraper to collect dinosaur information from the Natural History Museum website:

```bash
python scraper.py
```

The scraper discovers dinosaur profile links, collects available facts from randomly selected profiles, and saves the results to `dinosaurs.json`.

An internet connection is required to collect information from the source website.

## Running the Website

After the dinosaur data has been collected, start the Bottle application:

```bash
python app.py
```

Open your browser and visit the local address displayed by the application.

The website will display a five-question dinosaur trivia quiz.

## Running the Tests

Run the automated unit tests using:

```bash
python -m unittest test_quiz.py
```

The tests cover:

- Dinosaur profile parsing
- Scraping and data handling
- Question generation
- Quiz scoring
- Duplicate and missing-name handling

## Learning Objectives

This project demonstrates the use of:

- Web scraping to collect information from a public website.
- HTML parsing to extract structured data.
- JSON for storing and loading collected information.
- Python functions and modules to organize application logic.
- Random selection to generate trivia questions.
- Bottle to build a simple web application.
- Unit testing to verify program functionality and handle edge cases.
- Git and GitHub for version control and project development.

## Author

**Beauty Barua**

Computer Science Student

GitHub: https://github.com/BeautyBarua

## Disclaimer

This project was created for educational purposes as part of a Computer Science course assignment.

Dinosaur information is collected from the Natural History Museum's Dino Directory. Credit belongs to the Natural History Museum for the original information.
