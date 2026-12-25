%% Lesson 0004: one process per connection.
%%
%% The protocol is one command per line:
%%   LOGIN <name>
%%   SEND <name> <text>
-module(chat_conn).
-behaviour(gen_server).
-export([start_link/1, socket_ready/1, deliver/3]).
-export([init/1, handle_call/3, handle_cast/2, handle_info/2]).

%% --- called by other processes ---

start_link(Socket) ->
    gen_server:start_link(?MODULE, Socket, []).

socket_ready(Pid) ->
    gen_server:cast(Pid, socket_ready).

deliver(Pid, From, Text) ->
    gen_server:cast(Pid, {deliver, From, Text}).

%% --- runs inside the connection process ---

init(Socket) ->
    {ok, #{socket => Socket, user => undefined}}.

handle_call(_Request, _From, State) ->
    {reply, {error, unknown_call}, State}.

handle_cast(socket_ready, State = #{socket := Socket}) ->
    say(Socket, "HELLO, please LOGIN <name>"),
    read_one_more(Socket),
    {noreply, State};
handle_cast({deliver, From, Text}, State = #{socket := Socket}) ->
    say(Socket, ["FROM ", From, ": ", Text]),
    {noreply, State}.

%% The socket is in {active, once} mode: one line arrives as one message,
%% then nothing more until we ask. A fast client can't flood our mailbox.
handle_info({tcp, Socket, Line}, State = #{socket := Socket}) ->
    NewState = command(string:trim(Line), State),
    read_one_more(Socket),
    {noreply, NewState};
handle_info({tcp_closed, Socket}, State = #{socket := Socket}) ->
    {stop, normal, State};
handle_info({tcp_error, Socket, Reason}, State = #{socket := Socket}) ->
    {stop, {tcp_error, Reason}, State}.

command(<<"LOGIN ", Name/binary>>,
        State = #{socket := Socket, user := undefined}) ->
    case chat_router:login(Name, self()) of
        ok ->
            say(Socket, ["OK ", Name]),
            State#{user := Name};
        {error, taken} ->
            say(Socket, "ERROR name taken"),
            State
    end;
command(<<"SEND ", Rest/binary>>,
        State = #{socket := Socket, user := User})
  when User =/= undefined ->
    case binary:split(Rest, <<" ">>) of
        [To, Text] ->
            say(Socket, atom_to_list(chat_router:send(User, To, Text)));
        _ ->
            say(Socket, "ERROR use SEND <name> <text>")
    end,
    State;
command(_Line, State = #{socket := Socket}) ->
    say(Socket, "ERROR LOGIN first, then SEND <name> <text>"),
    State.

read_one_more(Socket) ->
    inet:setopts(Socket, [{active, once}]).

say(Socket, Text) ->
    gen_tcp:send(Socket, [Text, "\n"]).
