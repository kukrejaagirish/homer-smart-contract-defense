// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract VaultERC4626 {
    uint256 public totalSupply;
    uint256 public totalAssets;
    mapping(address => uint256) public balanceOf;

    function convertToShares(uint256 assets) public view returns (uint256 shares) {
        if (totalSupply == 0) {
            return assets;
        }
        return (assets * totalSupply) / totalAssets;
    }

    function deposit(uint256 assets) external returns (uint256 shares) {
        shares = convertToShares(assets);
        unchecked {
            totalSupply += shares;
            totalAssets += assets;
            balanceOf[msg.sender] += shares;
        }
    }
}
