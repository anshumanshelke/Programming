///////////////////////////////////////////////////////
//
//  Function name : AddTwoNumbers
//  Input :         int, int
//  Ouput :         int
//  Description :   Performs AddTwoNumbers of 2 floats
//  Date :          22/12/2026
//  Author :        Anshuman Shyam Shelke
//
///////////////////////////////////////////////////////
function AddTwoNumbers(
                    iVal1,      //First input
                    iVal2       //Second input
                )
{
    let iResult = 0             // To store final result
    iResult = iVal1 + iVal2     // Performed AddTwoNumbers
    return iResult              
}

///////////////////////////////////////////////////////
//
//  Applition to perform Addition of 2 float values
//
///////////////////////////////////////////////////////

function main()
{

    let iNo1 = 10               // To store first value
    let iNo2 = 11               // To store second value
    let iAns = 0                // To store final result value

    iAns = AddTwoNumbers(iNo1, iNo2)     

    console.log(`Addition of ${iNo1} and ${iNo2} is ${iAns}`)

}

main()


///////////////////////////////////////////////////////
//
//  Input :     10.0    11.0
//  Output :    21.0
//
///////////////////////////////////////////////////////