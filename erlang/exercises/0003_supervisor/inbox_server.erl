%% Lesson 0003: the inbox from lesson 0002, as a gen_server.
-module(inbox_server).
-behaviour(gen_server).
-export([start_link/1, deliver/3, read/1, crash/1]).
-export([init/1, handle_call/3, handle_cast/2]).

%% --- called by any process ---

%% Registered under the user's name, so callers survive a restart:
%% the pid changes, the name doesn't.
start_link(User) ->
    gen_server:start_link({local, User}, ?MODULE, User, []).

deliver(User, From, Body) ->
    gen_server:cast(User, {deliver, From, Body}).

read(User) ->
    gen_server:call(User, read).

crash(User) ->
    gen_server:cast(User, crash).

%% --- runs inside the inbox process ---

init(User) ->
    io:format("~p starting as ~p~n", [User, self()]),
    {ok, []}.

handle_call(read, _From, Messages) ->
    {reply, lists:reverse(Messages), []}.

handle_cast({deliver, From, Body}, Messages) ->
    {noreply, [{From, Body} | Messages]};
handle_cast(crash, _Messages) ->
    error(crashed_on_request).
