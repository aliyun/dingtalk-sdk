<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models;

use AlibabaCloud\Tea\Model;

class GetMinuteHistoryListRequest extends Model
{
    /**
     * @var int[]
     */
    public $bizTypes;

    /**
     * @var int
     */
    public $endTime;

    /**
     * @var int
     */
    public $maxResults;

    /**
     * @var string
     */
    public $nextToken;

    /**
     * @var int
     */
    public $order;

    /**
     * @var string
     */
    public $scene;

    /**
     * @var int
     */
    public $startTime;

    /**
     * @var int
     */
    public $transcribeStatus;

    /**
     * @var int[]
     */
    public $unionIds;
    protected $_name = [
        'bizTypes' => 'bizTypes',
        'endTime' => 'endTime',
        'maxResults' => 'maxResults',
        'nextToken' => 'nextToken',
        'order' => 'order',
        'scene' => 'scene',
        'startTime' => 'startTime',
        'transcribeStatus' => 'transcribeStatus',
        'unionIds' => 'unionIds',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizTypes) {
            $res['bizTypes'] = $this->bizTypes;
        }
        if (null !== $this->endTime) {
            $res['endTime'] = $this->endTime;
        }
        if (null !== $this->maxResults) {
            $res['maxResults'] = $this->maxResults;
        }
        if (null !== $this->nextToken) {
            $res['nextToken'] = $this->nextToken;
        }
        if (null !== $this->order) {
            $res['order'] = $this->order;
        }
        if (null !== $this->scene) {
            $res['scene'] = $this->scene;
        }
        if (null !== $this->startTime) {
            $res['startTime'] = $this->startTime;
        }
        if (null !== $this->transcribeStatus) {
            $res['transcribeStatus'] = $this->transcribeStatus;
        }
        if (null !== $this->unionIds) {
            $res['unionIds'] = $this->unionIds;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return GetMinuteHistoryListRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['bizTypes'])) {
            if (!empty($map['bizTypes'])) {
                $model->bizTypes = $map['bizTypes'];
            }
        }
        if (isset($map['endTime'])) {
            $model->endTime = $map['endTime'];
        }
        if (isset($map['maxResults'])) {
            $model->maxResults = $map['maxResults'];
        }
        if (isset($map['nextToken'])) {
            $model->nextToken = $map['nextToken'];
        }
        if (isset($map['order'])) {
            $model->order = $map['order'];
        }
        if (isset($map['scene'])) {
            $model->scene = $map['scene'];
        }
        if (isset($map['startTime'])) {
            $model->startTime = $map['startTime'];
        }
        if (isset($map['transcribeStatus'])) {
            $model->transcribeStatus = $map['transcribeStatus'];
        }
        if (isset($map['unionIds'])) {
            if (!empty($map['unionIds'])) {
                $model->unionIds = $map['unionIds'];
            }
        }

        return $model;
    }
}
