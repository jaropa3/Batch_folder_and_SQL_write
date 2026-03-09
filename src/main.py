import pandas as pd
import sys
from transform import data_cleaning, validate
from extract import read_input, read_folder
from config import PATH_FOLDER


def main():
    
    df = (
    read_folder(PATH_FOLDER)
    .pipe(data_cleaning)
    .pipe(validate)
    )
    df
    
if __name__ == "__main__":

    main()