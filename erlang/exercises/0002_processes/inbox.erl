%% Lesson 0002: a process that holds one user's messages, with no OTP.
-module(inbox).
-export([start/1, deliver/3, read/1, spawn_many/1]).
-export([loop/2]).

%% --- called by any process ---

start(User) ->
    spawn(?MODULE, loop, [User, []]).

deliver(Pid, From, Body) ->
    Pid ! {deliver, From, Body},
    ok.

%% Ask, then wait for the answer that carries our own reference.
read(Pid) ->
    Ref = make_ref(),
    Pid ! {read, self(), Ref},
    receive
        {Ref, Messages} -> {ok, Messages}
    after 1000 ->
        {error, timeout}
    end.

%% --- runs inside the inbox process ---

%% The state is an argument. "Changing" it means calling loop with a new one.
loop(User, Messages) ->
    receive
        {deliver, From, Body} ->
            loop(User, [{From, Body} | Messages]);
        {read, Caller, Ref} ->
            Caller ! {Ref, lists:reverse(Messages)},
            loop(User, []);
        crash ->
            error({crashed_on_request, User})
    end.

%% Start N idle inboxes and report the average memory of each, in bytes.
spawn_many(N) ->
    Before = erlang:memory(processes),
    Pids = [start(N1) || N1 <- lists:seq(1, N)],
    After = erlang:memory(processes),
    [exit(Pid, kill) || Pid <- Pids],
    {N, processes, (After - Before) div N, bytes_each}.
