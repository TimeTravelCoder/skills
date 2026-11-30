`timescale 1ns/1ps

module counter_tb;
    logic clk = 0;
    logic reset = 0;
    logic enable = 0;
    logic [3:0] count;
    counter dut (.*);

    task automatic check_count(input logic [3:0] expected);
        if (count !== expected)
            $fatal(1, "At %0t: expected %0d, got %0d", $time, expected, count);
    endtask

    task automatic tick(
        input logic next_reset,
        input logic next_enable,
        input logic [3:0] expected
    );
        reset = next_reset;
        enable = next_enable;
        #5 clk = 1;
        #1 check_count(expected);
        #4 clk = 0;
    endtask

    initial begin
        if ($test$plusargs("vcd")) begin
            $dumpfile("counter.vcd");
            $dumpvars(0, counter_tb);
        end

        tick(1, 0, 4'd0);
        tick(0, 0, 4'd0);

        for (int expected = 1; expected <= 15; expected++)
            tick(0, 1, expected[3:0]);

        tick(0, 0, 4'd15);
        tick(0, 1, 4'd0);
        tick(0, 1, 4'd1);

        // Reset asserted mid-cycle must wait for the rising edge.
        reset = 1;
        enable = 1;
        #2 check_count(4'd1);
        tick(1, 1, 4'd0);

        $display("PASS: synchronous reset, priority, count, hold, rollover");
        $finish;
    end
endmodule
