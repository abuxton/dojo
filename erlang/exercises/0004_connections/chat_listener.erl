%% Lesson 0004: owns the listening socket, and hands each new connection
%% to a process of its own.
-module(chat_listener).
-export([start_link/1]).
-export([init/1]).

%% proc_lib:start_link waits for init_ack, so the supervisor only carries on
%% once the port is open (or hears why it isn't).
start_link(Port) ->
    proc_lib:start_link(?MODULE, init, [Port]).

init(Port) ->
    %% backlog: how many clients may queue between two calls to accept.
    %% The default is 5, and a burst of clients fills that at once.
    Options = [binary, {packet, line}, {active, false},
               {reuseaddr, true}, {ip, loopback}, {backlog, 1024}],
    case gen_tcp:listen(Port, Options) of
        {ok, Listen} ->
            proc_lib:init_ack({ok, self()}),
            accept_loop(Listen);
        {error, Reason} ->
            exit({listen_failed, Port, Reason})
    end.

accept_loop(Listen) ->
    {ok, Socket} = gen_tcp:accept(Listen),
    {ok, Conn} = chat_conn_sup:start_conn(Socket),
    %% This process accepted the socket, so it owns it. Give it away
    %% first, then tell the new owner it may start reading.
    case gen_tcp:controlling_process(Socket, Conn) of
        ok -> chat_conn:socket_ready(Conn);
        {error, _Reason} -> exit(Conn, kill)
    end,
    accept_loop(Listen).
