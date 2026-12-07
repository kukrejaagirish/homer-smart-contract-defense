// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

interface IUniswapV2Pair {
    function getReserves() external view returns (uint112 reserve0, uint112 reserve1, uint32 blockTimestampLast);
}

interface IUniswapV3Pool {
    function slot0() external view returns (uint160 sqrtPriceX96, int24 tick, uint16 observationIndex, uint16 observationCardinality, uint16 observationCardinalityNext, uint8 feeProtocol, bool unlocked);
}

contract LendingPool {
    address public governance;
    IUniswapV2Pair public pair;
    IUniswapV3Pool public v3pool;

    function initialize(address _gov) external {
        governance = _gov;
    }

    function getCollateralPrice() public view returns (uint256) {
        (uint112 r0, uint112 r1, ) = pair.getReserves();
        return (uint256(r1) * 1e18) / uint256(r0);
    }

    function getV3Spot() public view returns (uint160) {
        (uint160 sqrtPriceX96, , , , , , ) = v3pool.slot0();
        return sqrtPriceX96;
    }
}
