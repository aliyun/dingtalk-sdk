<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vevent_1_0\Models;

use AlibabaCloud\Tea\Model;

class PushAppUserEventResponseBody extends Model
{
    /**
     * @var bool
     */
    public $duplicate;

    /**
     * @var string
     */
    public $eventId;

    /**
     * @var string
     */
    public $status;
    protected $_name = [
        'duplicate' => 'duplicate',
        'eventId' => 'eventId',
        'status' => 'status',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->duplicate) {
            $res['duplicate'] = $this->duplicate;
        }
        if (null !== $this->eventId) {
            $res['eventId'] = $this->eventId;
        }
        if (null !== $this->status) {
            $res['status'] = $this->status;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return PushAppUserEventResponseBody
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['duplicate'])) {
            $model->duplicate = $map['duplicate'];
        }
        if (isset($map['eventId'])) {
            $model->eventId = $map['eventId'];
        }
        if (isset($map['status'])) {
            $model->status = $map['status'];
        }

        return $model;
    }
}
