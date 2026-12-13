#!/usr/bin/env python3

import os


def generate_invitations(template, attendees):

    # Validate input types
    if not isinstance(template, str):
        print("Invalid template type.")
        return

    if not isinstance(attendees, list) or not all(isinstance(person, dict) for person in attendees):
        print("Invalid attendees type.")
        return

    # Check empty template
    if not template:
        print("Template is empty, no output files generated.")
        return

    # Check empty attendees list
    if not attendees:
        print("No data provided, no output files generated.")
        return

    # Process each attendee
    for index, attendee in enumerate(attendees, start=1):

        personalized_template = template

        # Replace placeholders
        for key in ["name", "event_title", "event_date", "event_location"]:
            value = attendee.get(key) or "N/A"

            personalized_template = personalized_template.replace(
                "{" + key + "}", str(value)
            )

        # Generate filename
        filename = f"output_{index}.txt"

        # Write output file
        try:
            with open(filename, "w") as file:
                file.write(personalized_template)

        except OSError as error:
            print(f"Error writing {filename}: {error}")
