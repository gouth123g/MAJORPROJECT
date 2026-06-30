import { useEffect,useState } from "react"
import { useNavigate } from "react-router-dom"

function Branch(){

const navigate = useNavigate()

const [data,setData] = useState([])

async function loadData(){

const response =
await fetch(
"http://127.0.0.1:8000/branch-ranks"
)

const result = await response.json()

setData(result.branch_ranks)
}

useEffect(()=>{

loadData()

},[])

return(

<div style={{
padding:"30px"
}}>

<button onClick={()=>navigate("/")}>
Back To Home
</button>

<h1>Branch Rankings</h1>

<table border="1" cellPadding="10">

<thead>

<tr>
<th>Name</th>
<th>Branch</th>
<th>Average</th>
</tr>

</thead>

<tbody>

{
data.map((item,index)=>(

<tr key={index}>

<td>{item[0]}</td>
<td>{item[1]}</td>
<td>{parseFloat(item[2]).toFixed(2)}</td>

</tr>

))
}

</tbody>

</table>

</div>
)
}

export default Branch