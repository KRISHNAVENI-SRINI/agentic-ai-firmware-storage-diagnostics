import csv


def read_storage_events():

    events = []

    with open("data/storage_events.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:
            events.append(row)

    return events