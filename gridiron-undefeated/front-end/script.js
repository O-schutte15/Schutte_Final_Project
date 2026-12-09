const players = [
  {
    name: "Example Quarterback",
    position: "QB",
    team: "Seattle Seahawks",
    era: "2010s",
    stat: "4,500",
    statName: "PASS YARDS",
  },
  {
    name: "Example Running Back",
    position: "RB",
    team: "Denver Broncos",
    era: "1990s",
    stat: "1,450",
    statName: "RUSH YARDS",
  },
  {
    name: "Example Receiver",
    position: "WR",
    team: "San Francisco 49ers",
    era: "2000s",
    stat: "1,300",
    statName: "REC YARDS",
  },
  {
    name: "Example Tight End",
    position: "TE",
    team: "Kansas City Chiefs",
    era: "2020s",
    stat: "950",
    statName: "REC YARDS",
  },
  {
    name: "Example Linebacker",
    position: "LB",
    team: "Pittsburgh Steelers",
    era: "1980s",
    stat: "120",
    statName: "TACKLES",
  },
  {
    name: "Example Cornerback",
    position: "CB",
    team: "New England Patriots",
    era: "2010s",
    stat: "6",
    statName: "INTERCEPTIONS",
  },
];

// Get the HTML elements
const playerGrid = document.getElementById("playerGrid");
const searchInput = document.getElementById("searchInput");
const filterButtons = document.querySelectorAll(".filter");

let selectedPosition = "All";

// Display players on the page
function displayPlayers() {
  const searchText = searchInput.value.toLowerCase();

  const filteredPlayers = players.filter(function (player) {
    const matchesSearch =
      player.name.toLowerCase().includes(searchText) ||
      player.team.toLowerCase().includes(searchText);

    const matchesPosition =
      selectedPosition === "All" || player.position === selectedPosition;

    return matchesSearch && matchesPosition;
  });

  playerGrid.innerHTML = "";
  const playerCount = document.getElementById("playerCount");

  playerCount.textContent = "Showing players: " + filteredPlayers.length;

  filteredPlayers.forEach(function (player) {
    const card = document.createElement("div");

    card.className = "player-card";

    card.innerHTML = `
            <span class="position-tag">${player.position}</span>
            <h3>${player.name}</h3>
            <p class="team">${player.team}</p>
            <p class="team">${player.era}</p>

            <div class="player-stats">
                <strong>${player.stat}</strong>
                <small>${player.statName}</small>
            </div>
        `;

    playerGrid.appendChild(card);
  });

  if (filteredPlayers.length === 0) {
    playerGrid.innerHTML = "<p>No players found.</p>";
  }
}

// Search when the user types
searchInput.addEventListener("input", displayPlayers);

// Filter players by position
filterButtons.forEach(function (button) {
  button.addEventListener("click", function () {
    filterButtons.forEach(function (btn) {
      btn.classList.remove("active");
    });

    button.classList.add("active");

    selectedPosition = button.dataset.position;

    displayPlayers();
  });
});

// Load players when the page opens
displayPlayers();
