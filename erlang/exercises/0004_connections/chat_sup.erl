%% Lesson 0004: the top of the tree.
%%
%%   chat_sup (rest_for_one)
%%   |-- chat_router       who is online, and what waits for whom
%%   |-- chat_conn_sup     one chat_conn child per connected socket
%%   `-- chat_listener     owns the listening socket and accepts
-module(chat_sup).
-behaviour(supervisor).
-export([start_link/1]).
-export([init/1]).

start_link(Port) ->
    supervisor:start_link({local, ?MODULE}, ?MODULE, Port).

%% Order matters. Children start top to bottom, and with rest_for_one a
%% crash also restarts everything started after the child that crashed.
init(Port) ->
    Flags = #{strategy => rest_for_one, intensity => 3, period => 10},
    Children =
        [#{id => router,
           start => {chat_router, start_link, []}},
         #{id => conn_sup,
           start => {chat_conn_sup, start_link, []},
           type => supervisor},
         #{id => listener,
           start => {chat_listener, start_link, [Port]}}],
    {ok, {Flags, Children}}.
