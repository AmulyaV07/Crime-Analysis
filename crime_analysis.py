def total_crime_by_year(df):

    df["TotalCrime"] = (
        df["Murder"]
        + df["Rape"]
        + df["Robbery"]
        + df["Assault"]
        + df["Burglary"]
        + df["CarTheft"]
    )

    return df[["Year", "TotalCrime"]]