$('#slider1, #slider2, #slider3').owlCarousel({
    loop: true,
    margin: 20,
    responsiveClass: true,
    responsive: {
        0: {
            items: 1,
            nav: false,
            autoplay: true,
        },
        600: {
            items: 3,
            nav: true,
            autoplay: true,
        },
        1000: {
            items: 5,
            nav: true,
            loop: true,
            autoplay: true,
        }
    }
})

let plus_cart=document.querySelectorAll(".plus-cart")
let minus_cart=document.querySelectorAll(".minus-cart")

plus_cart.forEach(function(btn){
    btn.addEventListener('click',function(){
        let id=btn.getAttribute("pid")
        console.log(id)

        fetch(`/pluscart/?prod_id=${id}`).then(response=>response.json())
        .then(data=>{
            console.log("update quantity",data.quantity)
            this.parentNode.querySelector("#quantity").innerText=data.quantity
            document.getElementById('amount').innerText=data.amount;
            document.getElementById('totalamt').innerText=data.totalamount


        })
    })
})

minus_cart.forEach(function(btn){
    btn.addEventListener('click',function(){
        let id=btn.getAttribute('pid')
        fetch(`/minuscart/?prod_id=${id}`).then(response=>response.json()).then(data=>{
            console.log('decresed quantity',data.quantity)
            this.parentNode.querySelector("#quantity").innerText=data.quantity
            document.getElementById('amount').innerText=data.amount
            document.getElementById('totalamt').innerText=data.totalamount
        })

    })
})

remove_Cart=document.querySelectorAll('.remove-cart')

remove_Cart.forEach(function(btn){
    btn.addEventListener('click',function(){
        let id=btn.getAttribute('pid')
        fetch(`/removecart/?prod_id=${id}`).then(response=>response.json()).then(data=>{
            console.log(`${id} item is remove in this cart`)
            this.closest(".cart-item").remove()
            document.getElementById('amount').innerText=data.amount
            document.getElementById('totalamt').innerText=data.totalamount
        })
    })
})

 
