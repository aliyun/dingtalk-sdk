<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountConcurrentDetailResponseBody;

use AlibabaCloud\Tea\Model;

class list_ extends Model
{
    /**
     * @var string
     */
    public $capacity;

    /**
     * @var string
     */
    public $conferenceId;

    /**
     * @var string
     */
    public $creator;

    /**
     * @var string
     */
    public $creatorName;

    /**
     * @var string
     */
    public $deptName;

    /**
     * @var string
     */
    public $endTime;

    /**
     * @var string
     */
    public $freeType;

    /**
     * @var string
     */
    public $peakMemberCount;

    /**
     * @var string
     */
    public $roomCode;

    /**
     * @var string
     */
    public $startTime;

    /**
     * @var string
     */
    public $timeLength;

    /**
     * @var string
     */
    public $title;

    /**
     * @var string
     */
    public $totalMemberCount;

    /**
     * @var string
     */
    public $userCount;
    protected $_name = [
        'capacity' => 'capacity',
        'conferenceId' => 'conferenceId',
        'creator' => 'creator',
        'creatorName' => 'creatorName',
        'deptName' => 'deptName',
        'endTime' => 'endTime',
        'freeType' => 'freeType',
        'peakMemberCount' => 'peakMemberCount',
        'roomCode' => 'roomCode',
        'startTime' => 'startTime',
        'timeLength' => 'timeLength',
        'title' => 'title',
        'totalMemberCount' => 'totalMemberCount',
        'userCount' => 'userCount',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->capacity) {
            $res['capacity'] = $this->capacity;
        }
        if (null !== $this->conferenceId) {
            $res['conferenceId'] = $this->conferenceId;
        }
        if (null !== $this->creator) {
            $res['creator'] = $this->creator;
        }
        if (null !== $this->creatorName) {
            $res['creatorName'] = $this->creatorName;
        }
        if (null !== $this->deptName) {
            $res['deptName'] = $this->deptName;
        }
        if (null !== $this->endTime) {
            $res['endTime'] = $this->endTime;
        }
        if (null !== $this->freeType) {
            $res['freeType'] = $this->freeType;
        }
        if (null !== $this->peakMemberCount) {
            $res['peakMemberCount'] = $this->peakMemberCount;
        }
        if (null !== $this->roomCode) {
            $res['roomCode'] = $this->roomCode;
        }
        if (null !== $this->startTime) {
            $res['startTime'] = $this->startTime;
        }
        if (null !== $this->timeLength) {
            $res['timeLength'] = $this->timeLength;
        }
        if (null !== $this->title) {
            $res['title'] = $this->title;
        }
        if (null !== $this->totalMemberCount) {
            $res['totalMemberCount'] = $this->totalMemberCount;
        }
        if (null !== $this->userCount) {
            $res['userCount'] = $this->userCount;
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
        if (isset($map['capacity'])) {
            $model->capacity = $map['capacity'];
        }
        if (isset($map['conferenceId'])) {
            $model->conferenceId = $map['conferenceId'];
        }
        if (isset($map['creator'])) {
            $model->creator = $map['creator'];
        }
        if (isset($map['creatorName'])) {
            $model->creatorName = $map['creatorName'];
        }
        if (isset($map['deptName'])) {
            $model->deptName = $map['deptName'];
        }
        if (isset($map['endTime'])) {
            $model->endTime = $map['endTime'];
        }
        if (isset($map['freeType'])) {
            $model->freeType = $map['freeType'];
        }
        if (isset($map['peakMemberCount'])) {
            $model->peakMemberCount = $map['peakMemberCount'];
        }
        if (isset($map['roomCode'])) {
            $model->roomCode = $map['roomCode'];
        }
        if (isset($map['startTime'])) {
            $model->startTime = $map['startTime'];
        }
        if (isset($map['timeLength'])) {
            $model->timeLength = $map['timeLength'];
        }
        if (isset($map['title'])) {
            $model->title = $map['title'];
        }
        if (isset($map['totalMemberCount'])) {
            $model->totalMemberCount = $map['totalMemberCount'];
        }
        if (isset($map['userCount'])) {
            $model->userCount = $map['userCount'];
        }

        return $model;
    }
}
