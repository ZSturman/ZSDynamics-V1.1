const subscribeForm = document.getElementById('subscribe-form');

subscribeForm.addEventListener('submit', function(event){
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    if(!name || !email){
        alert('Please enter a name and email');
        event.preventDefault();
    }
})
const subscribeModal = document.getElementById('subscribe-modal');

subscribeModal.addEventListener('submit', function(event){
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    if(!name || !email){
        alert('Please enter a name and email');
        event.preventDefault();
    }
})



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


window.addEventListener('scroll', function(e){
    const target = document.querySelectorAll('.scroll');

    var index = 0, length = target.length;

    for (index; index < length; index++){
        var pos = window.pageYOffset* target[index].dataset.rate;

        if(target[index].dataset.direction === "vertspin"){
            var posS = window.pageYOffset * target[index].dataset.rateSpin;

            target[index].style.transform = 'translate3d(0px,'+pos+'px, 0px) rotate('+posS+'deg)';
        }

        if(target[index].dataset.direction === 'vertical'){
            target[index].style.transform = 'translate3d(0px,'+pos+'px, 0px)';
        }
        if(target[index].dataset.direction === 'horizontal'){
            var posX = window.pageYOffset * target[index].dataset.ratex;
            var posY = window.pageYOffset * target[index].dataset.ratey;

            target[index].style.transform = 'translate3d('+posX+'px, '+posY+'px, 0px)';
        }
        if(target[index].dataset.direction === 'rotate'){
            if(target[index].id === 'mag_glass_full'){
                target[index].style.transformOrigin = '0% 80%';
            }
            if(target[index].id === 'uiux_icon_paint_brush'){
                target[index].style.transformOrigin = '100% 100%';
            }
            if(target[index].id === 'async_arrow_small'){
                target[index].style.transformOrigin = '50% 50%';
            }
            if(target[index].id === 'async_arrow_big'){
                target[index].style.transformOrigin = '50% 50%';
            }
        target[index].style.transform = 'rotate('+pos+'deg)';
        }

        
    }
    
})


const svgElements = document.querySelectorAll(".svg-icon");

svgElements.forEach(function(svg) {
  const textId = svg.dataset.textId;
  const text = document.getElementById(textId);

  svg.addEventListener("mouseover", function() {
    text.style.fontWeight = "bold";
  });

  svg.addEventListener("mouseout", function() {
    text.style.fontWeight = "normal";
  });
});
