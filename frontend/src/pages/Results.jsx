    import { useState } from "react"
import { useNavigate } from "react-router-dom"

function Results(){

const navigate = useNavigate()

const [usn,setUsn] = useState("")
const [result,setResult] = useState([])

async function searchResult(){

const response =
await fetch(
`http://127.0.0.1:8000/result/${usn}`
)

const data = await response.json()

setResult(data.result)
}

return(

<div style={styles.body}>

<header style={styles.header}>

<h1>MGRK Results Portal</h1>

<button
style={styles.back}
onClick={()=>navigate("/")}
>
Back To Home
</button>

</header>

<div style={styles.container}>

<input
type="text"
placeholder="Enter USN"
value={usn}
onChange={(e)=>setUsn(e.target.value)}
style={styles.input}
/>

<button
style={styles.search}
onClick={searchResult}
>
Get Result
</button>

{
result.length > 0 && (

<div style={styles.card}>

<h2>Student Details</h2>

<p><b>Name:</b> {result[0][0]}</p>
<p><b>USN:</b> {result[0][1]}</p>
<p><b>Branch:</b> {result[0][2]}</p>
<p><b>College:</b> MGRK College</p>

<table style={styles.table}>

<thead>

<tr>
<th>Subject</th>
<th>Marks</th>
</tr>

</thead>

<tbody>

{
result.map((item,index)=>(

<tr key={index}>

<td>{item[4]}</td>
<td>{item[5]}</td>

</tr>

))
}

</tbody>

</table>

</div>

)
}

</div>

</div>
)
}

const styles = {

body:{
background:"#eef2ff",
minHeight:"100vh",
fontFamily:"Arial"
},

header:{
background:"#1e3a8a",
padding:"20px",
color:"white",
display:"flex",
justifyContent:"space-between"
},

back:{
padding:"10px 18px",
border:"none",
borderRadius:"10px"
},

container:{
width:"90%",
margin:"auto",
marginTop:"30px"
},

input:{
padding:"12px",
width:"300px",
borderRadius:"10px",
border:"1px solid #ccc"
},

search:{
padding:"12px 20px",
marginLeft:"10px",
background:"#2563eb",
color:"white",
border:"none",
borderRadius:"10px"
},

card:{
background:"white",
padding:"20px",
marginTop:"25px",
borderRadius:"12px"
},

table:{
width:"100%",
marginTop:"20px",
borderCollapse:"collapse"
}
}

export default Results