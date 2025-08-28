import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pytz
import datetime
from scraper import scrape_info

app = FastAPI()

# Allowing all middleware is optional, but good practice for dev purposes
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# http://127.0.0.1:8000/
@app.get("/scrape")
def predict( url: str ):
    """
    Scrape from a URL
    """
    # print("\n⭐️ Use case: predict")

    scrape_info

    return { "greeting": "Scraped data goes here" }

@app.get("/")
def root():
    return { "greeting": "Hello" }
