document.querySelectorAll('.product-card').forEach(card =>{ 
    card.addEventListener('mousemove',(e)=> { 
        // Ozgina qimirlash effekti (tilt) qo'shish mumkin 
        let xAxis = (window.innerWidth / 2 - e.pageX)/ 25; 
        let yAxis =(window.innerHeight / 2 - e.pageY)/ 25; 
        // card.style.transform ='rotateY(${xAxis}deg)rotatex(${yAxis}deg)'; 
    }); 
 
    // Tugmani bosganda feedback 
    const btn = card.querySelector('.buy-btn'); 
    btn.addEventListener('click', function(){ 
        this.innerText ="Savatga qo'shildi"; 
        this.style.background = "#34c759" ; // Apple Green 
        setTimeout((O) => {  
            this.innerText ="Sotib olish"; 
            this.style.background ="rgba(0, 113, 227,0.8)"; 
        }, 2000); 
    }); 
});

// Miqdorni boshqarish
const minusBtn = document.getElementById('minus');
const plusBtn = document.getElementById('plus');
const qtyInput = document.getElementById('qty-input');

plusBtn.addEventListener('click', () => {
    qtyInput.value = parseInt(qtyInput.value) + 1;
});

minusBtn.addEventListener('click', () => {
    if (parseInt(qtyInput.value) > 1) {
        qtyInput.value = parseInt(qtyInput.value) - 1;
    }
});

// Sotib olish tugmasi animatsiyasi
const buyBtn = document.getElementById('buy-now');
const btnText = buyBtn.querySelector('.btn-text');

buyBtn.addEventListener('click', function() {
    this.classList.add('success');
    btnText.innerText = "Savatga qo'shildi!";
    
    // 2 soniyadan keyin eski holiga qaytarish
    setTimeout(() => {
        this.classList.remove('success');
        btnText.innerText = "Savatga qo'shish";
    }, 2500);
}); 
