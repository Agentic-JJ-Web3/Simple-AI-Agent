import logging
import os
from dotenv import load_dotenv
load_dotenv()

# Quiet any leftover noises
logging.getLogger('openai').setLevel(logging.ERROR)

from tasks import tech_crew



if __name__ == "__main__":
    friends = os.getenv('FRIENDS_EMAILS', '')
    all_recipients = os.getenv('EMAIL_USER') + (',' + friends if friends else '')
    result = tech_crew.kickoff(inputs={'recipients': all_recipients})  # If task uses {recipients}
    print(result)