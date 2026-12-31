<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetMinuteHistoryListResponseBody;

use AlibabaCloud\Tea\Model;

class list_ extends Model
{
    /**
     * @var int
     */
    public $bizType;

    /**
     * @var string
     */
    public $clearReason;

    /**
     * @var int
     */
    public $duration;

    /**
     * @var int
     */
    public $isCleared;

    /**
     * @var bool
     */
    public $isRedirected;

    /**
     * @var int
     */
    public $latestBeginTime;

    /**
     * @var string
     */
    public $scene;

    /**
     * @var int
     */
    public $spaceSize;

    /**
     * @var string
     */
    public $title;

    /**
     * @var string
     */
    public $unionId;

    /**
     * @var string
     */
    public $userName;

    /**
     * @var string
     */
    public $userRole;

    /**
     * @var string
     */
    public $uuid;
    protected $_name = [
        'bizType' => 'bizType',
        'clearReason' => 'clearReason',
        'duration' => 'duration',
        'isCleared' => 'isCleared',
        'isRedirected' => 'isRedirected',
        'latestBeginTime' => 'latestBeginTime',
        'scene' => 'scene',
        'spaceSize' => 'spaceSize',
        'title' => 'title',
        'unionId' => 'unionId',
        'userName' => 'userName',
        'userRole' => 'userRole',
        'uuid' => 'uuid',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizType) {
            $res['bizType'] = $this->bizType;
        }
        if (null !== $this->clearReason) {
            $res['clearReason'] = $this->clearReason;
        }
        if (null !== $this->duration) {
            $res['duration'] = $this->duration;
        }
        if (null !== $this->isCleared) {
            $res['isCleared'] = $this->isCleared;
        }
        if (null !== $this->isRedirected) {
            $res['isRedirected'] = $this->isRedirected;
        }
        if (null !== $this->latestBeginTime) {
            $res['latestBeginTime'] = $this->latestBeginTime;
        }
        if (null !== $this->scene) {
            $res['scene'] = $this->scene;
        }
        if (null !== $this->spaceSize) {
            $res['spaceSize'] = $this->spaceSize;
        }
        if (null !== $this->title) {
            $res['title'] = $this->title;
        }
        if (null !== $this->unionId) {
            $res['unionId'] = $this->unionId;
        }
        if (null !== $this->userName) {
            $res['userName'] = $this->userName;
        }
        if (null !== $this->userRole) {
            $res['userRole'] = $this->userRole;
        }
        if (null !== $this->uuid) {
            $res['uuid'] = $this->uuid;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return list_
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['bizType'])) {
            $model->bizType = $map['bizType'];
        }
        if (isset($map['clearReason'])) {
            $model->clearReason = $map['clearReason'];
        }
        if (isset($map['duration'])) {
            $model->duration = $map['duration'];
        }
        if (isset($map['isCleared'])) {
            $model->isCleared = $map['isCleared'];
        }
        if (isset($map['isRedirected'])) {
            $model->isRedirected = $map['isRedirected'];
        }
        if (isset($map['latestBeginTime'])) {
            $model->latestBeginTime = $map['latestBeginTime'];
        }
        if (isset($map['scene'])) {
            $model->scene = $map['scene'];
        }
        if (isset($map['spaceSize'])) {
            $model->spaceSize = $map['spaceSize'];
        }
        if (isset($map['title'])) {
            $model->title = $map['title'];
        }
        if (isset($map['unionId'])) {
            $model->unionId = $map['unionId'];
        }
        if (isset($map['userName'])) {
            $model->userName = $map['userName'];
        }
        if (isset($map['userRole'])) {
            $model->userRole = $map['userRole'];
        }
        if (isset($map['uuid'])) {
            $model->uuid = $map['uuid'];
        }

        return $model;
    }
}
