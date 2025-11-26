let addButton = document.getElementById("add")
let form = document.getElementById("delegationForm")
let update = document.querySelectorAll(".update")
let trash = document.querySelectorAll(".trash")
let close = document.getElementById("close")
let saveButton =document.getElementById('sbmt')




//hide and Show Form
addButton.addEventListener('click',()=>{
    form.reset()
   form.classList.toggle('active')
  

})


// update Form

update.forEach(button=>{
    button.addEventListener('click',(e)=>{
        let mainTr = e.target.parentElement.closest('tr')
         let id = mainTr.children[1].innerText
        let name = mainTr.children[2].innerText
        let desc = mainTr.children[3].innerText
        let date = mainTr.children[4].innerText
        
        document.getElementById('uname').value = name
        document.getElementById('tname').value = desc
        document.getElementById('date').value = date
        document.getElementById('id').value = id
        document.getElementById('sbmt').innerHTML = "Update" 
        
          form.classList.add('active')
          
    })
})


// close Form
close.addEventListener('click',(e)=>{
  form.classList.remove('active')
   
})


//search Data from table

function searchData(){
  let searchValue = document.getElementById('search').value.toLowerCase()
  
  let table = document.getElementById('tasktable')
  let rows = table.rows
  for(var i = 0 ; i< rows.length ;i++){
   let userName =  rows[i].cells[2].innerText.toLowerCase()
   let index  = userName.indexOf(searchValue)
   if(index >= 0){
    rows[i].style.display ="table-row"
   }else{
    rows[i].style.display="none"
   }
   
  }

}


