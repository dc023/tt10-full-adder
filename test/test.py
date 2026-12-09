import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_project(dut):

    dut._log.info("Starting full adder verification")

    # Initialize Tiny Tapeout interface
    dut.ena.value = 1
    dut.clk.value = 0
    dut.rst_n.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    await Timer(10, units="us")
    dut.rst_n.value = 1

    # Test all eight input combinations
    for a in range(2):
        for b in range(2):
            for cin in range(2):

                dut.ui_in.value = a | (b << 1) | (cin << 2)

                await Timer(20, units="us")

                total = a + b + cin

                expected_sum = total & 1
                expected_cout = (total >> 1) & 1

                expected = expected_sum | (expected_cout << 1)

                actual = int(dut.uo_out.value)

                assert actual == expected, (
                    f"FAIL: A={a}, B={b}, Cin={cin}"
                )

                dut._log.info(
                    f"PASS: A={a} B={b} Cin={cin} "
                    f"Sum={expected_sum} Cout={expected_cout}"
                )

    dut._log.info("PASS: All 8 full adder test cases")
