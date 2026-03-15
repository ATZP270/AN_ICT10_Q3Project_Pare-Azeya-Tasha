from pyscript import document # type: ignore

players = [
    "Ayson, K.",
    "Basilio, B.",
    "Basilio, S",
    "Becker, Y.",
    "Buñag, E.",
    "Castro, S.",
    "Capati, M",
    "Chua, J.",
    "Crisostomo, A.",
    "David, V.",
    "Dizon, S.",
    "Dumandan, M.",
    "Ferrer, S.",
    "Galang, G.",
    "Garcia, A.",
    "Gorospe, K.",
    "Joson, M.",
    "Marcelo, C.",
    "Manaloto, Z.",
    "Muyrong, A.",
    "Pangilinan, Z",
    "Panlaqui, M",
    "Pare, T.",
    "Ponio, M.",
    "Sunga, Q.",
    "Sze, D.",
    "Wijangco, P.",
    "Yabut, T."
]


def show():
    ul = document.getElementById("players")
    ul.innerHTML = ""

    for p in players:
        li = document.createElement("li")
        li.innerText = p
        ul.appendChild(li)

    c = document.getElementById("count")
    c.innerText = str(len(players))

show()