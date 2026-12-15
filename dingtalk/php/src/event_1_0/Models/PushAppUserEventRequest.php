<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vevent_1_0\Models;

use AlibabaCloud\Tea\Model;

class PushAppUserEventRequest extends Model
{
    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $eventId;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $eventKey;

    /**
     * @var string
     */
    public $occurredAt;

    /**
     * @description This parameter is required.
     *
     * @var mixed
     */
    public $payload;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $payloadSchemaVersion;

    /**
     * @description This parameter is required.
     *
     * @var string[]
     */
    public $userIds;
    protected $_name = [
        'eventId' => 'eventId',
        'eventKey' => 'eventKey',
        'occurredAt' => 'occurredAt',
        'payload' => 'payload',
        'payloadSchemaVersion' => 'payloadSchemaVersion',
        'userIds' => 'userIds',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->eventId) {
            $res['eventId'] = $this->eventId;
        }
        if (null !== $this->eventKey) {
            $res['eventKey'] = $this->eventKey;
        }
        if (null !== $this->occurredAt) {
            $res['occurredAt'] = $this->occurredAt;
        }
        if (null !== $this->payload) {
            $res['payload'] = $this->payload;
        }
        if (null !== $this->payloadSchemaVersion) {
            $res['payloadSchemaVersion'] = $this->payloadSchemaVersion;
        }
        if (null !== $this->userIds) {
            $res['userIds'] = $this->userIds;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return PushAppUserEventRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['eventId'])) {
            $model->eventId = $map['eventId'];
        }
        if (isset($map['eventKey'])) {
            $model->eventKey = $map['eventKey'];
        }
        if (isset($map['occurredAt'])) {
            $model->occurredAt = $map['occurredAt'];
        }
        if (isset($map['payload'])) {
            $model->payload = $map['payload'];
        }
        if (isset($map['payloadSchemaVersion'])) {
            $model->payloadSchemaVersion = $map['payloadSchemaVersion'];
        }
        if (isset($map['userIds'])) {
            if (!empty($map['userIds'])) {
                $model->userIds = $map['userIds'];
            }
        }

        return $model;
    }
}
