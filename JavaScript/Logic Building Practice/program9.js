function AddTwoNumbers(
                    iVal1,      //First input
                    iVal2       //Second input
                )
{
    let iResult = 0             // To store final result
    iResult = iVal1 + iVal2     // Performed AddTwoNumbers
    return iResult              
}

function main()
{

    let iNo1 = 10               // To store first value
    let iNo2 = 11               // To store second value
    let iAns = 0                // To store final result value

    iAns = AddTwoNumbers(iNo1, iNo2)     

    console.log(`Addition of ${iNo1} and ${iNo2} is ${iAns}`)

}

main()