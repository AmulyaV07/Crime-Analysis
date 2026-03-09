from data_loader import load_data
from crime_analysis import total_crime_by_year
from trend_detector import crime_growth
from report_generator import generate_report

def main():

    path = "data/crime.csv"

    df = load_data(path)

    crime_data = total_crime_by_year(df)

    growth = crime_growth(crime_data)

    generate_report(crime_data, growth)


if __name__ == "__main__":
    main()