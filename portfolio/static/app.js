// Intercept contact/subscribe actions and mailto links to show a
// deprecation alert pointing users to zachary-sturman.com. This keeps
// the UI intact but prevents server-side email actions in static mode.
function showDeprecationAlert() {
    alert('This site is deprecated for contact and subscriptions. Please visit zachary-sturman.com for up-to-date contact info and projects.');
}

// Intercept mailto links
document.addEventListener('click', function (e) {
    const anchor = e.target.closest && e.target.closest('a');
    if (!anchor) return;
    const href = anchor.getAttribute('href') || '';
    if (href.startsWith('mailto:')) {
        e.preventDefault();
        showDeprecationAlert();
    }
});

// Intercept subscribe/contact forms if present
const subscribeForm = document.getElementById('subscribe-form');
if (subscribeForm) {
    subscribeForm.addEventListener('submit', function(event){
        event.preventDefault();
        showDeprecationAlert();
    });
}

const subscribeModal = document.getElementById('subscribe-modal');
if (subscribeModal) {
    subscribeModal.addEventListener('submit', function(event){
        event.preventDefault();
        showDeprecationAlert();
    });
}

// Intercept contact form that previously posted to /send_mail
const contactForm = document.querySelector('form[action="/send_mail"]');
if (contactForm) {
    contactForm.addEventListener('submit', function(event){
        event.preventDefault();
        showDeprecationAlert();
    });
}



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
