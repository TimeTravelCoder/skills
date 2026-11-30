`timescale 1ns/1ps
`default_nettype none

module tb_digital;
    reg a, b, cin;
    wire sum, cout;
    reg clk = 0;
    reg rst = 0;
    reg d = 0;
    wire q;

    full_adder adder(a, b, cin, sum, cout);
    dff storage(clk, rst, d, q);
    always #5 clk = ~clk;

    task automatic check_q(input logic expected, input string scenario);
        if (q !== expected)
            $fatal(1, "%s: q=%b expected=%b at %0t", scenario, q, expected, $time);
    endtask

    initial begin : test_adder
        reg [1:0] expected;
        for (int vector = 0; vector < 8; vector++) begin
            {a, b, cin} = vector[2:0];
            expected = {1'b0, a} + {1'b0, b} + {1'b0, cin};
            #1;
            if ({cout, sum} !== expected)
                $fatal(1, "adder inputs %b expected %b got %b", {a,b,cin}, expected, {cout,sum});
        end
        $display("PASS full_adder: all 8 vectors");
    end

    initial begin
        $dumpfile("digital.vcd");
        $dumpvars(0, tb_digital);
        #1;
        check_q(1'bx, "uninitialized without a clock edge");
        rst = 1;
        d = 1;
        @(posedge clk); #1;
        check_q(1'b0, "synchronous reset has priority over d");

        @(negedge clk); #1;
        rst = 0;
        #1;
        check_q(1'b0, "no capture during low phase");
        @(posedge clk); #1;
        check_q(1'b1, "d sampled at rising edge");
        #1; d = 0;
        #1; check_q(1'b1, "no capture during high phase");
        @(negedge clk); #1;
        check_q(1'b1, "falling edge does not sample");
        @(posedge clk); #1;
        check_q(1'b0, "new d sampled at next rising edge");
        @(negedge clk); #1;
        d = 1;
        @(posedge clk); #1;
        check_q(1'b1, "normal capture before second reset");
        rst = 1;
        #1; check_q(1'b1, "asserting synchronous reset between edges preserves q");
        @(posedge clk); #1;
        check_q(1'b0, "second reset takes effect at rising edge");
        $display("PASS dff: initial X, edges, holds and synchronous reset");
        $finish;
    end

    initial begin
        #100;
        $fatal(1, "simulation timeout");
    end
endmodule

`default_nettype wire
