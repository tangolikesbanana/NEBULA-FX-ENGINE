-- NEBULA-FX-ENGINE | CameraShake
-- Client-side ModuleScript. Call Shake() from a LocalScript.
-- Example: local Shake = require(game.ReplicatedStorage.CameraShake)
--          Shake.Shake(0.35, 0.25)

local RunService = game:GetService("RunService")
local CameraShake = {}
local connection: RBXScriptConnection? = nil

function CameraShake.Shake(duration: number?, magnitude: number?)
	local camera = workspace.CurrentCamera
	if not camera then return end
	local length = math.max(0.05, duration or 0.25)
	local strength = math.max(0, magnitude or 0.2)
	local started = os.clock()
	local baseCFrame = camera.CFrame

	if connection then connection:Disconnect() end
	connection = RunService.RenderStepped:Connect(function()
		local alpha = math.clamp((os.clock() - started) / length, 0, 1)
		local fade = 1 - alpha
		local offset = Vector3.new(
			(math.random() - 0.5) * 2 * strength * fade,
			(math.random() - 0.5) * 2 * strength * fade,
			0
		)
		camera.CFrame = baseCFrame * CFrame.new(offset)
		if alpha >= 1 then
			camera.CFrame = baseCFrame
			connection:Disconnect()
			connection = nil
		end
	end)
end

return CameraShake
