%% Lesson 0003: a supervisor that keeps two inboxes alive.
-module(inbox_sup).
-behaviour(supervisor).
-export([start_link/0]).
-export([init/1]).

start_link() ->
    supervisor:start_link({local, ?MODULE}, ?MODULE, []).

init([]) ->
    Flags = #{strategy => one_for_one,
              intensity => 3,   % more than 3 restarts...
              period => 10},    % ...within 10 seconds: give up
    {ok, {Flags, [inbox(ada), inbox(bob)]}}.

inbox(User) ->
    #{id => User,
      start => {inbox_server, start_link, [User]},
      restart => permanent}.
