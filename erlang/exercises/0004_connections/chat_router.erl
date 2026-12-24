%% Lesson 0004: knows who is online, and keeps messages for those who aren't.
-module(chat_router).
-behaviour(gen_server).
-export([start_link/0, login/2, send/3, online/0]).
-export([init/1, handle_call/3, handle_cast/2, handle_info/2]).

%% --- called by other processes ---

start_link() ->
    gen_server:start_link({local, ?MODULE}, ?MODULE, [], []).

login(Name, Pid) ->
    gen_server:call(?MODULE, {login, Name, Pid}).

send(From, To, Text) ->
    gen_server:call(?MODULE, {send, From, To, Text}).

online() ->
    gen_server:call(?MODULE, online).

%% --- runs inside the router process ---

%% online:  #{Name => Pid}
%% waiting: #{Name => [{From, Text}]}, newest first
init([]) ->
    {ok, #{online => #{}, waiting => #{}}}.

handle_call({login, Name, Pid}, _From, State) ->
    #{online := Online, waiting := Waiting} = State,
    case Online of
        #{Name := _Someone} ->
            {reply, {error, taken}, State};
        #{} ->
            %% We hear about it when this process ends, however it ends.
            monitor(process, Pid),
            Saved = lists:reverse(maps:get(Name, Waiting, [])),
            [chat_conn:deliver(Pid, From, Text) || {From, Text} <- Saved],
            {reply, ok, State#{online := Online#{Name => Pid},
                               waiting := maps:remove(Name, Waiting)}}
    end;
handle_call({send, From, To, Text}, _From, State) ->
    #{online := Online, waiting := Waiting} = State,
    case Online of
        #{To := Pid} ->
            chat_conn:deliver(Pid, From, Text),
            {reply, sent, State};
        #{} ->
            Saved = maps:get(To, Waiting, []),
            NewWaiting = Waiting#{To => [{From, Text} | Saved]},
            {reply, stored, State#{waiting := NewWaiting}}
    end;
handle_call(online, _From, State = #{online := Online}) ->
    {reply, Online, State}.

handle_cast(_Message, State) ->
    {noreply, State}.

handle_info({'DOWN', _Ref, process, Pid, _Reason}, State) ->
    #{online := Online} = State,
    StillOnline = maps:filter(fun(_Name, P) -> P =/= Pid end, Online),
    {noreply, State#{online := StillOnline}}.
