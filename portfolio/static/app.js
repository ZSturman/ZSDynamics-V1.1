var showBtn = document.getElementById("showMore");
var hideBtn = document.getElementById("showLess");

var charInfo = document.getElementById("charInfo");

function showMore(){
    if (charInfo.classList.contains("d-none")){
        charInfo.classList.remove("d-none")
    };

    if (showBtn.classList.contains("d-block")){
        showBtn.classList.remove("d-block")
        showBtn.classList.add("d-none")
    }

    if (hideBtn.classList.contains("d-none")){
        hideBtn.classList.remove("d-none")
        hideBtn.classList.add("d-block")
    }

}

function showLess(){
    if (!charInfo.classList.contains("d-none")){
        charInfo.classList.add("d-none")
    };

    if (showBtn.classList.contains("d-none")){
        showBtn.classList.remove("d-none")
        showBtn.classList.add("d-block")
    }

    if (hideBtn.classList.contains("d-block")){
        hideBtn.classList.remove("d-block")
        hideBtn.classList.add("d-none")
    }

}