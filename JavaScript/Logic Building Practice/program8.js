function Addition(iVal1, iVal2)
{
    let iResult = 0 
    iResult = iVal1 + iVal2
    return iResult
}

function main()
{
    // since JS need HTML cover to take inputs- 
    // we'll practice on the hard coded values

    let iNo1 = 10
    let iNo2 = 11

    let iAns = 0

    iAns = Addition(iNo1, iNo2)

    console.log(iAns)

}

main()