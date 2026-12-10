Gridiron Undefeated

About the Project

Gridiron Undefeated is a historical NFL player database and roster-building game. The project allows users to search through NFL players, filter by position, and build their own team using 12 different roster positions.

The goal of the project is to bring players from different eras of NFL history together and allow users to create their own all-time team.

How to Download and Run the Project
Step 1: Download the Project
Open the Gridiron Undefeated GitHub repository.
Click the green Code button.
Click Download ZIP.
Find the downloaded ZIP file on your computer.
Right-click it and select Extract All.
Open Visual Studio Code.
Click File, then Open Folder.
Find and select the extracted gridiron-undefeated project folder.

Step 2: Install the Packages
In Visual Studio Code, click Terminal at the top.
Select New Terminal.
Make sure the terminal is in the main gridiron-undefeated folder.
Type the following command and press Enter:
npm install
Wait for it to finish.

Step 3: Install Python and Pandas
Make sure Python is installed.
In the terminal, type:
pip install pandas
Press Enter and wait for it to finish.

Step 4: Create the Database
Make sure your terminal is in the main gridiron-undefeated folder.
Type:

python scripts/seed_database.py

Press Enter.
Wait for the script to import the player information from the CSV files.
When it finishes, the database will be created in the data folder.
Step 5: Start the Server
Open a terminal in the main gridiron-undefeated folder.
Type:
node server.js
Press Enter.
You should see a message saying the server is running at http://localhost:3000.
Leave this terminal open.

Step 6: Start the Website
Open a second terminal in Visual Studio Code.
Type:
cd front-end
Press Enter.
Type:
npx vite --host
Press Enter.
Wait for Vite to display a local website address.
Open that address in your web browser.

The website should now be running!

Tools Used

HTML and CSS
JavaScript
Python
SQLite
Express
Vite

AI Disclosure

I started this project in May of 2026 and so my memory is not the best but I know for the data cleaning I had Chat GPT Assist me in the data cleaning proccess. I also used it to assist with some of the debugging if I myslef couldn't figure it out after multiple attempts to figure it out myself which did not happen very often throughout this entire project as I kept this relalatively simple and would like to continue to build on it over time. I did use it as a planning partner when I first started with is becasue it's on my biggest struggle with project I haver overall. I had to have it dial down how extragagent it's orginal plans I didn't want to rely on AI for this at all so when It would suggest plans or changes I had to reming it constanlty that I'd like to keep it simple and make sure I understand what's happening
