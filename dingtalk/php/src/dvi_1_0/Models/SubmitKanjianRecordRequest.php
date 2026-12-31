<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models;

use AlibabaCloud\Tea\Model;

class SubmitKanjianRecordRequest extends Model
{
    /**
     * @description This parameter is required.
     *
     * @example clip-001
     *
     * @var string
     */
    public $bizId;

    /**
     * @description This parameter is required.
     *
     * @example task0001
     *
     * @var string
     */
    public $mainTaskId;

    /**
     * @description This parameter is required.
     *
     * @example manager1234
     *
     * @var string
     */
    public $operatorUserId;

    /**
     * @example 1760000000000
     *
     * @var int
     */
    public $startTime;

    /**
     * @var string
     */
    public $title;

    /**
     * @description This parameter is required.
     *
     * @example https://example.com/clip.mp4
     *
     * @var string
     */
    public $videoUrl;
    protected $_name = [
        'bizId' => 'bizId',
        'mainTaskId' => 'mainTaskId',
        'operatorUserId' => 'operatorUserId',
        'startTime' => 'startTime',
        'title' => 'title',
        'videoUrl' => 'videoUrl',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizId) {
            $res['bizId'] = $this->bizId;
        }
        if (null !== $this->mainTaskId) {
            $res['mainTaskId'] = $this->mainTaskId;
        }
        if (null !== $this->operatorUserId) {
            $res['operatorUserId'] = $this->operatorUserId;
        }
        if (null !== $this->startTime) {
            $res['startTime'] = $this->startTime;
        }
        if (null !== $this->title) {
            $res['title'] = $this->title;
        }
        if (null !== $this->videoUrl) {
            $res['videoUrl'] = $this->videoUrl;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return SubmitKanjianRecordRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['bizId'])) {
            $model->bizId = $map['bizId'];
        }
        if (isset($map['mainTaskId'])) {
            $model->mainTaskId = $map['mainTaskId'];
        }
        if (isset($map['operatorUserId'])) {
            $model->operatorUserId = $map['operatorUserId'];
        }
        if (isset($map['startTime'])) {
            $model->startTime = $map['startTime'];
        }
        if (isset($map['title'])) {
            $model->title = $map['title'];
        }
        if (isset($map['videoUrl'])) {
            $model->videoUrl = $map['videoUrl'];
        }

        return $model;
    }
}
