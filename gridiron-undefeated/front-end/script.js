const searchInput = document.getElementById("searchInput");
const playerGrid = document.getElementById("playerGrid");
const positionButtons = document.querySelectorAll("[data-position]");

let selectedPosition = "All";

async function loadPlayers() {
  const search = searchInput.value;

  const params = new URLSearchParams({
    search: search,
    position: selectedPosition,
  });

  playerGrid.textContent = "Loading players...";

  try {
    const response = await fetch(`/api/players?${params}`);

    if (!response.ok) {
      throw new Error("Could not load players.");
    }

    const players = await response.json();

    displayPlayers(players);
  } catch (error) {
    playerGrid.textContent = "Unable to load players. Please try again.";
    console.error(error);
  }
}

function displayPlayers(players) {
  playerGrid.innerHTML = "";

  if (players.length === 0) {
    playerGrid.textContent = "No players found.";
    return;
  }

  players.forEach((player) => {
    const card = document.createElement("div");
    card.classList.add("player-card");

    const name = document.createElement("h3");
    name.textContent = player.player_name;

    const position = document.createElement("p");
    position.textContent = player.primary_position || "Unassigned";

    card.appendChild(name);
    card.appendChild(position);

    playerGrid.appendChild(card);
  });
}

searchInput.addEventListener("input", loadPlayers);

positionButtons.forEach((button) => {
  button.addEventListener("click", () => {
    selectedPosition = button.dataset.position;
    loadPlayers();
  });
});

loadPlayers();
