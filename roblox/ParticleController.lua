-- NEBULA-FX-ENGINE | ParticleController
-- Put this ModuleScript in ReplicatedStorage or another shared location.
-- Example: local FX = require(game.ReplicatedStorage.ParticleController)
--          FX.Emit(workspace.Part.Attachment.ParticleEmitter, 35)

local ParticleController = {}

function ParticleController.Emit(emitter: ParticleEmitter, count: number?)
	assert(emitter and emitter:IsA("ParticleEmitter"), "Emit expects a ParticleEmitter")
	emitter:Emit(math.max(0, math.floor(count or 20)))
end

function ParticleController.SetEnabled(emitter: ParticleEmitter, enabled: boolean)
	assert(emitter and emitter:IsA("ParticleEmitter"), "SetEnabled expects a ParticleEmitter")
	emitter.Enabled = enabled
end

function ParticleController.SetBurst(emitter: ParticleEmitter, count: number?, duration: number?)
	assert(emitter and emitter:IsA("ParticleEmitter"), "SetBurst expects a ParticleEmitter")
	local amount = math.max(0, math.floor(count or 40))
	local activeTime = math.max(0, duration or 0.15)
	emitter.Enabled = true
	emitter:Emit(amount)
	task.delay(activeTime, function()
		if emitter.Parent then emitter.Enabled = false end
	end)
end

return ParticleController
