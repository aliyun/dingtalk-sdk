<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountResourceUsageDetailResponseBody;

use AlibabaCloud\Tea\Model;

class list_ extends Model
{
    /**
     * @var string
     */
    public $bizType;

    /**
     * @var string
     */
    public $jobNumber;

    /**
     * @var string
     */
    public $scene;

    /**
     * @var string
     */
    public $sceneCode;

    /**
     * @var int[]
     */
    public $startTime;

    /**
     * @var string
     */
    public $taskUuid;

    /**
     * @var string
     */
    public $title;

    /**
     * @var string
     */
    public $unionId;

    /**
     * @var int
     */
    public $used;

    /**
     * @var string
     */
    public $userDept;

    /**
     * @var string
     */
    public $userName;
    protected $_name = [
        'bizType' => 'bizType',
        'jobNumber' => 'jobNumber',
        'scene' => 'scene',
        'sceneCode' => 'sceneCode',
        'startTime' => 'startTime',
        'taskUuid' => 'taskUuid',
        'title' => 'title',
        'unionId' => 'unionId',
        'used' => 'used',
        'userDept' => 'userDept',
        'userName' => 'userName',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizType) {
            $res['bizType'] = $this->bizType;
        }
        if (null !== $this->jobNumber) {
            $res['jobNumber'] = $this->jobNumber;
        }
        if (null !== $this->scene) {
            $res['scene'] = $this->scene;
        }
        if (null !== $this->sceneCode) {
            $res['sceneCode'] = $this->sceneCode;
        }
        if (null !== $this->startTime) {
            $res['startTime'] = $this->startTime;
        }
        if (null !== $this->taskUuid) {
            $res['taskUuid'] = $this->taskUuid;
        }
        if (null !== $this->title) {
            $res['title'] = $this->title;
        }
        if (null !== $this->unionId) {
            $res['unionId'] = $this->unionId;
        }
        if (null !== $this->used) {
            $res['used'] = $this->used;
        }
        if (null !== $this->userDept) {
            $res['userDept'] = $this->userDept;
        }
        if (null !== $this->userName) {
            $res['userName'] = $this->userName;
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
        if (isset($map['jobNumber'])) {
            $model->jobNumber = $map['jobNumber'];
        }
        if (isset($map['scene'])) {
            $model->scene = $map['scene'];
        }
        if (isset($map['sceneCode'])) {
            $model->sceneCode = $map['sceneCode'];
        }
        if (isset($map['startTime'])) {
            $model->startTime = $map['startTime'];
        }
        if (isset($map['taskUuid'])) {
            $model->taskUuid = $map['taskUuid'];
        }
        if (isset($map['title'])) {
            $model->title = $map['title'];
        }
        if (isset($map['unionId'])) {
            $model->unionId = $map['unionId'];
        }
        if (isset($map['used'])) {
            $model->used = $map['used'];
        }
        if (isset($map['userDept'])) {
            $model->userDept = $map['userDept'];
        }
        if (isset($map['userName'])) {
            $model->userName = $map['userName'];
        }

        return $model;
    }
}
