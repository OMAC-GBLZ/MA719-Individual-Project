# Return the standard deviation as a percentage of the mean
def get_cv(sd, mean):
    return (sd / mean) * 100

#Return the mean of a list of CVs
def get_average_cv(cvs):
    return sum(cvs) / len(cvs)

#Print the count and percentage of each category in a column
def get_categoric_descriptives(data, field):
    values = data[field]
    counts = values.value_counts()

    print(f"\n--- {field} ---")

    for category, count in counts.items():
        percentage = (count / len(values)) * 100
        print(f"{category}: {count} ({percentage:.2f}%)")

#Print the number of penguins and the sex distribution for each species
def get_sex_by_species(data):
    
    for species in ["Adelie", "Chinstrap", "Gentoo"]:
        group = data[data["species"] == species]

        print(f"\n{species} (n={len(group)})")
        get_categoric_descriptives(group, "sex")

#Return the deviation % from the mean
def get_deviation(value, mean):
    difference = value - mean
    if difference < 0:
        difference = -difference
    return (difference / mean) * 100
