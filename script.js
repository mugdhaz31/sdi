console.log("hello")
employee = [ 
    {empid : 101 , name : "prachi", age : 21},
     {empid : 102 , name : "om", age : 23},
      {empid : 103 , name : "sai", age : 24},
       {empid : 104 , name : "piya", age : 25},
]

console.log(employee)
function calculate(btn){
no1=parseInt(document.getElementById("t1").value);

no2=parseInt(document.getElementById("t2").value);

result=0;

if(btn=="Add")
    result=no1+no2;

else if(btn=="Sub")
    result-no1-no2;

else if(btn=="Mul")
    result=no1*no2;

else if(btn=="Div") 
    result=no1/no2;
}

console.log("hello");

cityArr = ["Pune", "Nagpur", "Bangalore", "Mumbai", "hyd", "Patna", "Delhi"];

function filterCityArr(value) {
    let result = cityArr.filter(city =>
        city.toLowerCase().startsWith(value.toLowerCase())
    );

    document.getElementById("d1").innerText = result.join(", ");
}
