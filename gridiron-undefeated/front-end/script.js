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

    const slot = document.createElement("select");

    const rosterSlots = [
      "QB",
      "RB",
      "WR1",
      "WR2",
      "TE",
      "O-Line",
      "D-Line",
      "LB",
      "CB1",
      "CB2",
      "S1",
      "S2",
    ];

    rosterSlots.forEach((rosterSlot) => {
      const option = document.createElement("option");
      option.value = rosterSlot;
      option.textContent = rosterSlot;
      slot.appendChild(option);
    });

    const addButton = document.createElement("button");
    addButton.textContent = "Add to Roster";

    addButton.addEventListener("click", () => {
      addToRoster(player.player_id, slot.value);
    });

    card.appendChild(name);
    card.appendChild(position);
    card.appendChild(slot);
    card.appendChild(addButton);

    playerGrid.appendChild(card);
  });
}

async function addToRoster(playerId, rosterSlot) {
  try {
    const response = await fetch("/api/roster", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        player_id: playerId,
        roster_slot: rosterSlot,
      }),
    });

    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error);
    }

    alert("Player added to roster!");
    loadRoster();
  } catch (error) {
    alert(error.message);
  }
}

async function loadRoster() {
  const rosterGrid = document.getElementById("rosterGrid");

  try {
    const response = await fetch("/api/roster");

    if (!response.ok) {
      throw new Error("Could not load roster.");
    }

    const roster = await response.json();
    rosterGrid.innerHTML = "";

    const slots = [
      "QB",
      "RB",
      "WR1",
      "WR2",
      "TE",
      "O-Line",
      "D-Line",
      "LB",
      "CB1",
      "CB2",
      "S1",
      "S2",
    ];

    slots.forEach((slot) => {
      const player = roster.find((p) => p.roster_slot === slot);

      const card = document.createElement("div");
      card.classList.add("player-card");

      const heading = document.createElement("h3");
      heading.textContent = slot;

      const name = document.createElement("p");
      name.textContent = player ? player.player_name : "Empty";

      card.appendChild(heading);
      card.appendChild(name);

      if (player) {
        const removeButton = document.createElement("button");
        removeButton.textContent = "Remove";

        removeButton.addEventListener("click", () => {
          removeFromRoster(slot);
        });

        card.appendChild(removeButton);
      }

      rosterGrid.appendChild(card);
    });
  } catch (error) {
    rosterGrid.textContent = "Unable to load roster.";
    console.error(error);
  }
}

async function removeFromRoster(slot) {
  try {
    const response = await fetch(`/api/roster/${encodeURIComponent(slot)}`, {
      method: "DELETE",
    });

    if (!response.ok) {
      throw new Error("Unable to remove player.");
    }

    loadRoster();
  } catch (error) {
    alert(error.message);
  }
}
searchInput.addEventListener("input", loadPlayers);

positionButtons.forEach((button) => {
  button.addEventListener("click", () => {
    selectedPosition = button.dataset.position;
    loadPlayers();
  });
});

loadPlayers();
loadRoster();
